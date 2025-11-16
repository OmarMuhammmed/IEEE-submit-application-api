from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os
import uuid
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)

# --- Configuration ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, 'uploads')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = int(os.environ.get('MAX_CONTENT_LENGTH', 16 * 1024 * 1024))  # 16MB default
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', f'sqlite:///{os.path.join(BASE_DIR, "applications.db")}')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# CORS Configuration
cors_origins = os.environ.get('CORS_ORIGINS', '*')
if cors_origins != '*':
    # Support multiple origins separated by comma
    origins_list = [origin.strip() for origin in cors_origins.split(',')]
    CORS(app, origins=origins_list)
else:
    CORS(app, origins='*')

db = SQLAlchemy(app)

# --- Database Model ---
class Application(db.Model):
    id = db.Column(db.String(36), primary_key=True)  # UUID
    full_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    faculty = db.Column(db.String(100), nullable=False)
    cv_file = db.Column(db.String(200), nullable=True)
    submitted_at = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(20), default='pending')

# Create tables
with app.app_context():
    db.create_all()

# --- Routes ---
@app.route('/')
def home():
    return jsonify({
        'message': 'IEEE Application Form API',
        'endpoints': {
            'POST /api/applications': 'Submit new application',
            'GET /api/applications': 'Get all applications',
            'GET /api/applications/<id>': 'Get specific application',
            'GET /api/uploads/<filename>': 'Download/view CV file'
        }
    })

@app.route('/api/applications', methods=['POST'])
def create_application():
    try:
        data = request.form
        required_fields = ['fullName', 'email', 'phone', 'faculty']
        for field in required_fields:
            if field not in data or not data[field]:
                return jsonify({'error': f'Missing required field: {field}'}), 400

        # Handle file upload
        cv_file = None
        if 'cvFile' in request.files:
            file = request.files['cvFile']
            if file.filename != '':
                filename = f"{uuid.uuid4()}_{file.filename}"
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(filepath)
                cv_file = filename

        new_app = Application(
            id=str(uuid.uuid4()),
            full_name=data['fullName'],
            email=data['email'],
            phone=data['phone'],
            faculty=data['faculty'],
            cv_file=cv_file
        )
        db.session.add(new_app)
        db.session.commit()

        return jsonify({
            'message': 'Application submitted successfully',
            'application': {
                'id': new_app.id,
                'fullName': new_app.full_name,
                'email': new_app.email,
                'phone': new_app.phone,
                'faculty': new_app.faculty,
                'cvFile': new_app.cv_file,
                'cvFileUrl': f'/api/uploads/{new_app.cv_file}' if new_app.cv_file else None,
                'submittedAt': new_app.submitted_at.isoformat(),
                'status': new_app.status
            }
        }), 201

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/applications', methods=['GET'])
def get_applications():
    try:
        apps = Application.query.all()
        return jsonify({
            'total': len(apps),
            'applications': [
                {
                    'id': app.id,
                    'fullName': app.full_name,
                    'email': app.email,
                    'phone': app.phone,
                    'faculty': app.faculty,
                    'cvFile': app.cv_file,
                    'cvFileUrl': f'/api/uploads/{app.cv_file}' if app.cv_file else None,
                    'submittedAt': app.submitted_at.isoformat(),
                    'status': app.status
                } for app in apps
            ]
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/applications/<string:app_id>', methods=['GET'])
def get_application(app_id):
    try:
        app_obj = Application.query.get(app_id)
        if app_obj:
            return jsonify({
                'id': app_obj.id,
                'fullName': app_obj.full_name,
                'email': app_obj.email,
                'phone': app_obj.phone,
                'faculty': app_obj.faculty,
                'cvFile': app_obj.cv_file,
                'cvFileUrl': f'/api/uploads/{app_obj.cv_file}' if app_obj.cv_file else None,
                'submittedAt': app_obj.submitted_at.isoformat(),
                'status': app_obj.status
            }), 200
        else:
            return jsonify({'error': 'Application not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/uploads/<filename>', methods=['GET'])
def download_file(filename):
    """Download or view uploaded CV files"""
    try:
        return send_from_directory(app.config['UPLOAD_FOLDER'], filename, as_attachment=False)
    except FileNotFoundError:
        return jsonify({'error': 'File not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# --- Run Server ---
if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)

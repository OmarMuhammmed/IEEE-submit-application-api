from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import os
from datetime import datetime

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend access

# Simple JSON file storage
DATA_FILE = 'applications.json'

def load_applications():
    """Load applications from JSON file"""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def save_applications(applications):
    """Save applications to JSON file"""
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(applications, f, ensure_ascii=False, indent=2)

@app.route('/')
def home():
    return jsonify({
        'message': 'IEEE Application Form API',
        'endpoints': {
            'POST /api/applications': 'Submit new application',
            'GET /api/applications': 'Get all applications',
            'GET /api/applications/<id>': 'Get specific application'
        }
    })

@app.route('/api/applications', methods=['POST'])
def create_application():
    """Create new application (POST)"""
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['fullName', 'email', 'phone', 'faculty']
        for field in required_fields:
            if field not in data or not data[field]:
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        # Load existing applications
        applications = load_applications()
        
        # Create new application with ID and timestamp
        new_application = {
            'id': len(applications) + 1,
            'fullName': data['fullName'],
            'email': data['email'],
            'phone': data['phone'],
            'faculty': data['faculty'],
            'cvFile': data.get('cvFile', ''),
            'submittedAt': datetime.now().isoformat(),
            'status': 'pending'
        }
        
        applications.append(new_application)
        save_applications(applications)
        
        return jsonify({
            'message': 'Application submitted successfully',
            'application': new_application
        }), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/applications', methods=['GET'])
def get_applications():
    """Get all applications (GET)"""
    try:
        applications = load_applications()
        return jsonify({
            'total': len(applications),
            'applications': applications
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/applications/<int:app_id>', methods=['GET'])
def get_application(app_id):
    """Get specific application by ID"""
    try:
        applications = load_applications()
        application = next((app for app in applications if app['id'] == app_id), None)
        
        if application:
            return jsonify(application), 200
        else:
            return jsonify({'error': 'Application not found'}), 404
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
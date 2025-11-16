"""
Simple test script to verify API endpoints
"""
import requests
import json

BASE_URL = "http://localhost:5000"

def test_home():
    print("\n1. Testing GET / (Home endpoint)...")
    response = requests.get(f"{BASE_URL}/")
    print(f"   Status: {response.status_code}")
    print(f"   Response: {json.dumps(response.json(), indent=2)}")
    return response.status_code == 200

def test_create_application():
    print("\n2. Testing POST /api/applications (Create application)...")
    data = {
        'fullName': 'Test User',
        'email': 'test@example.com',
        'phone': '+1234567890',
        'faculty': 'Computer Science'
    }
    response = requests.post(f"{BASE_URL}/api/applications", data=data)
    print(f"   Status: {response.status_code}")
    print(f"   Response: {json.dumps(response.json(), indent=2)}")
    
    if response.status_code == 201:
        return response.json()['application']['id']
    return None

def test_create_application_with_file():
    print("\n2b. Testing POST /api/applications with CV file...")
    
    # Create a dummy PDF file for testing
    import io
    dummy_pdf = io.BytesIO(b'%PDF-1.4 Dummy PDF content for testing')
    dummy_pdf.name = 'test_cv.pdf'
    
    data = {
        'fullName': 'Test User With CV',
        'email': 'testcv@example.com',
        'phone': '+1234567891',
        'faculty': 'Engineering'
    }
    files = {'cvFile': ('test_cv.pdf', dummy_pdf, 'application/pdf')}
    
    response = requests.post(f"{BASE_URL}/api/applications", data=data, files=files)
    print(f"   Status: {response.status_code}")
    result = response.json()
    print(f"   Response: {json.dumps(result, indent=2)}")
    
    if response.status_code == 201:
        cv_file = result['application'].get('cvFile')
        cv_url = result['application'].get('cvFileUrl')
        return result['application']['id'], cv_file, cv_url
    return None, None, None

def test_download_cv(cv_url):
    print(f"\n6. Testing GET {cv_url} (Download CV file)...")
    response = requests.get(f"{BASE_URL}{cv_url}")
    print(f"   Status: {response.status_code}")
    print(f"   Content-Type: {response.headers.get('Content-Type', 'N/A')}")
    print(f"   Content-Length: {len(response.content)} bytes")
    return response.status_code == 200

def test_get_all_applications():
    print("\n3. Testing GET /api/applications (Get all applications)...")
    response = requests.get(f"{BASE_URL}/api/applications")
    print(f"   Status: {response.status_code}")
    data = response.json()
    print(f"   Total applications: {data.get('total', 0)}")
    return response.status_code == 200

def test_get_application_by_id(app_id):
    print(f"\n4. Testing GET /api/applications/{app_id} (Get specific application)...")
    response = requests.get(f"{BASE_URL}/api/applications/{app_id}")
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        print(f"   Response: {json.dumps(response.json(), indent=2)}")
    return response.status_code == 200

def test_missing_fields():
    print("\n5. Testing POST with missing fields (Error handling)...")
    data = {
        'fullName': 'Test User'
        # Missing required fields
    }
    response = requests.post(f"{BASE_URL}/api/applications", data=data)
    print(f"   Status: {response.status_code}")
    print(f"   Response: {json.dumps(response.json(), indent=2)}")
    return response.status_code == 400

if __name__ == "__main__":
    print("=" * 60)
    print("IEEE Application API - Test Suite")
    print("=" * 60)
    print(f"\nTesting API at: {BASE_URL}")
    print("Make sure the server is running: python app.py")
    print("=" * 60)
    
    try:
        # Run tests
        test_home()
        app_id = test_create_application()
        app_id_with_cv, cv_file, cv_url = test_create_application_with_file()
        test_get_all_applications()
        
        if app_id:
            test_get_application_by_id(app_id)
        
        test_missing_fields()
        
        if cv_url:
            test_download_cv(cv_url)
        
        print("\n" + "=" * 60)
        print("✓ All tests completed!")
        print("=" * 60)
        
    except requests.exceptions.ConnectionError:
        print("\n❌ ERROR: Could not connect to the API server.")
        print("   Please make sure the server is running:")
        print("   python app.py")
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")

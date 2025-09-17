#!/usr/bin/env python3
"""
Test script for Service 2 - Entity Recognizer
"""
import requests
import json

def test_service2(base_url):
    """Test Service 2 endpoints"""
    print(f"🧪 Testing Service 2 at: {base_url}")
    print("=" * 50)
    
    # Test 1: Health Check
    print("\n1️⃣ Testing Health Check...")
    try:
        response = requests.get(f"{base_url}/")
        if response.status_code == 200:
            print("✅ Health check passed!")
            print(f"Response: {json.dumps(response.json(), indent=2)}")
        else:
            print(f"❌ Health check failed: {response.status_code}")
            print(f"Response: {response.text}")
    except Exception as e:
        print(f"❌ Health check error: {str(e)}")
    
    # Test 2: Entity Extraction
    print("\n2️⃣ Testing Entity Extraction...")
    test_document = """
    This employment agreement is entered into between ABC Corporation, 
    a company incorporated in Mumbai, Maharashtra, and John Smith, 
    residing at Delhi, India. The employee shall receive a monthly 
    salary of ₹75,000 and shall report to Manager Sarah Johnson.
    """
    
    try:
        response = requests.post(
            f"{base_url}/extract",
            json={"text": test_document.strip()},
            headers={"Content-Type": "application/json"}
        )
        if response.status_code == 200:
            print("✅ Entity extraction passed!")
            result = response.json()
            print(f"Total Entities: {result.get('total_entities', 0)}")
            print(f"Entity Types: {result.get('entity_types', [])}")
            entities = result.get('entities', {})
            for entity_type, entity_list in entities.items():
                print(f"  {entity_type}: {[e['text'] for e in entity_list]}")
        else:
            print(f"❌ Entity extraction failed: {response.status_code}")
            print(f"Response: {response.text}")
    except Exception as e:
        print(f"❌ Entity extraction error: {str(e)}")
    
    # Test 3: Empty Text Handling
    print("\n3️⃣ Testing Empty Text Handling...")
    try:
        response = requests.post(
            f"{base_url}/extract",
            json={"text": ""},
            headers={"Content-Type": "application/json"}
        )
        if response.status_code == 400:
            print("✅ Empty text handling passed!")
            print(f"Error message: {response.json().get('error', 'No error message')}")
        else:
            print(f"⚠️ Expected 400 error, got: {response.status_code}")
    except Exception as e:
        print(f"❌ Empty text test error: {str(e)}")
    
    print("\n" + "=" * 50)
    print("🎯 Service 2 testing completed!")

if __name__ == "__main__":
    # Replace this with your actual Service 2 URL
    service_url = input("Enter your Service 2 URL (from Railway dashboard): ").strip()
    if not service_url:
        print("❌ Please provide a valid URL")
        exit(1)
    
    # Remove trailing slash if present
    service_url = service_url.rstrip('/')
    
    # Add https:// if not present
    if not service_url.startswith(('http://', 'https://')):
        service_url = f"https://{service_url}"
    
    test_service2(service_url)

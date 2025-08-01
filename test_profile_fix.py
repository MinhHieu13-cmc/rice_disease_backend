import requests
import json

# Base URL
base_url = 'http://localhost:8000'

# Login
def login_user(username, password):
    url = f"{base_url}/auth/login/"
    data = {
        "username": username,
        "password": password
    }
    response = requests.post(url, data=data)
    print("Login Response:", response.status_code)
    if response.status_code == 200:
        return response.json()
    return None

# Get user profile
def get_user_profile(token):
    url = f"{base_url}/auth/profile/"
    headers = {
        "Authorization": f"Token {token}"
    }
    response = requests.get(url, headers=headers)
    print("Get Profile Response:", response.status_code)
    if response.status_code == 200:
        return response.json()
    return None

# Main test function
def test_profile_fix():
    # Login with existing user
    login_data = login_user("testuser", "testpassword123")
    
    if not login_data:
        print("Login failed. Make sure you have a user with these credentials.")
        return
    
    token = login_data.get('token')
    
    # Get user profile
    profile_data = get_user_profile(token)
    if profile_data:
        print("Profile access successful!")
        print("Profile Data:", json.dumps(profile_data, indent=2))
    else:
        print("Failed to access profile.")

if __name__ == "__main__":
    test_profile_fix()
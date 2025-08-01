import requests
import json
import os
from PIL import Image
import tempfile

# Base URL
base_url = 'http://localhost:8000'

# Register a new user
def register_user():
    url = f"{base_url}/auth/register/"
    data = {
        "username": "testuser",
        "password": "testpassword123",
        "password2": "testpassword123",
        "email": "test@example.com",
        "first_name": "Test",
        "last_name": "User"
    }
    response = requests.post(url, data=data)
    print("Register Response:", response.status_code)
    if response.status_code == 201:
        return response.json()
    return None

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

# Update user profile
def update_user_profile(token, profile_data):
    url = f"{base_url}/auth/profile/"
    headers = {
        "Authorization": f"Token {token}"
    }
    response = requests.put(url, data=profile_data, headers=headers)
    print("Update Profile Response:", response.status_code)
    if response.status_code == 200:
        return response.json()
    return None

# Create a test image
def create_test_image():
    # Create a temporary file
    temp_file = tempfile.NamedTemporaryFile(suffix='.jpg', delete=False)
    temp_filename = temp_file.name
    temp_file.close()

    # Create a simple image
    image = Image.new('RGB', (100, 100), color='red')
    image.save(temp_filename)

    return temp_filename

# Upload avatar
def upload_avatar(token, avatar_path, profile_data=None):
    url = f"{base_url}/auth/profile/"
    headers = {
        "Authorization": f"Token {token}"
    }

    # Prepare files and data
    files = {
        "avatar": open(avatar_path, "rb")
    }

    data = profile_data or {}

    response = requests.put(url, headers=headers, files=files, data=data)
    print("Upload Avatar Response:", response.status_code)

    if response.status_code == 200:
        return response.json()
    return None

# Main test function
def test_user_profile_api():
    # Try to login with existing user or register a new one
    login_data = login_user("testuser", "testpassword123")

    if not login_data:
        print("Login failed, trying to register...")
        register_data = register_user()
        if not register_data:
            print("Registration failed")
            return
        token = register_data.get('token')
    else:
        token = login_data.get('token')

    # Get user profile
    profile_data = get_user_profile(token)
    print("Initial Profile Data:", json.dumps(profile_data, indent=2))

    # Update user profile
    update_data = {
        "phone_number": "1234567890",
        "description": "This is a test description",
        "full_name": "Test User Full Name"
    }
    updated_profile = update_user_profile(token, update_data)
    print("Updated Profile Data:", json.dumps(updated_profile, indent=2))

    # Test avatar upload to Cloudinary
    print("\n--- Testing Avatar Upload to Cloudinary ---")
    try:
        # Create a test image
        test_image_path = create_test_image()
        print(f"Created test image at: {test_image_path}")

        # Upload the avatar
        avatar_data = {
            "phone_number": "1234567890",
            "description": "This is a test description with avatar",
            "full_name": "Test User Full Name"
        }
        profile_with_avatar = upload_avatar(token, test_image_path, avatar_data)

        if profile_with_avatar:
            print("Avatar uploaded successfully to Cloudinary!")
            print("Profile with Avatar URL:", profile_with_avatar.get('profile', {}).get('avatar'))
        else:
            print("Failed to upload avatar to Cloudinary")

        # Clean up the test image
        os.unlink(test_image_path)
        print(f"Deleted test image: {test_image_path}")
    except Exception as e:
        print(f"Error during avatar upload test: {str(e)}")

if __name__ == "__main__":
    test_user_profile_api()

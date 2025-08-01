# User Profile API

This document describes the User Profile API that has been implemented in the rice_disease_backend project.

## Overview

A new UserProfile model has been created that links one-to-one with the User model. The UserProfile model contains the following fields:
- Phone number
- Self description
- Full name
- Avatar

API endpoints have been created to get and update user profile information.

## Models

### UserProfile

```python
class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    full_name = models.CharField(max_length=100, blank=True, null=True)
    avatar = CloudinaryField('image', folder='avatars', blank=True, null=True)
```

## API Endpoints

### Get User Profile

**URL:** `/auth/profile/`
**Method:** `GET`
**Authentication:** Required (Token Authentication)
**Response:**
```json
{
  "id": 1,
  "username": "testuser",
  "email": "test@example.com",
  "first_name": "Test",
  "last_name": "User",
  "profile": {
    "phone_number": "1234567890",
    "description": "This is a test description",
    "full_name": "Test User Full Name",
    "avatar": null
  }
}
```

### Update User Profile

**URL:** `/auth/profile/`
**Method:** `PUT`
**Authentication:** Required (Token Authentication)
**Request Body:**
```json
{
  "phone_number": "1234567890",
  "description": "This is a test description",
  "full_name": "Test User Full Name"
}
```
**Response:**
```json
{
  "id": 1,
  "username": "testuser",
  "email": "test@example.com",
  "first_name": "Test",
  "last_name": "User",
  "profile": {
    "phone_number": "1234567890",
    "description": "This is a test description",
    "full_name": "Test User Full Name",
    "avatar": null
  }
}
```

## Testing

A test script has been created to test the User Profile API. To run the test script:

1. Start the Django development server:
```
python manage.py runserver
```

2. In a separate terminal, run the test script:
```
python test_user_profile_api.py
```

The test script will:
1. Try to login with an existing user or register a new one
2. Get the user's profile data
3. Update the user's profile data with test values
4. Get the updated profile data

## Uploading Avatar

To upload an avatar, you can use a multipart/form-data request with a file field named "avatar". For example, using the `requests` library in Python:

```python
import requests

url = "http://localhost:8000/auth/profile/"
headers = {
    "Authorization": f"Token {token}"
}
files = {
    "avatar": open("path/to/avatar.jpg", "rb")
}
data = {
    "phone_number": "1234567890",
    "description": "This is a test description",
    "full_name": "Test User Full Name"
}
response = requests.put(url, headers=headers, files=files, data=data)
```

## Cloudinary Integration

The avatar images are now stored in Cloudinary, a cloud-based image and video management service. This provides several benefits:
1. Images are stored in the cloud, reducing server storage requirements
2. Automatic image optimization and transformation
3. Fast delivery through a global CDN
4. Backup and redundancy for uploaded images

### Configuration

Cloudinary is configured in the Django settings:

```python
# Cloudinary settings
CLOUDINARY_STORAGE = {
    'CLOUD_NAME': 'your-cloud-name',
    'API_KEY': 'your-api-key',
    'API_SECRET': 'your-api-secret',
}

# Use Cloudinary for media storage
DEFAULT_FILE_STORAGE = 'cloudinary_storage.storage.MediaCloudinaryStorage'
```

Replace 'your-cloud-name', 'your-api-key', and 'your-api-secret' with your actual Cloudinary credentials.

### Avatar URLs

When retrieving a user profile, the avatar URL will be a Cloudinary URL that looks like:
```
https://res.cloudinary.com/your-cloud-name/image/upload/v1234567890/avatars/user_avatar.jpg
```

This URL can be used directly in image tags or as a background image in CSS.

## Implementation Details

1. A UserProfile model has been created in `api/models.py`
2. Signal handlers have been set up to automatically create and update a UserProfile whenever a User is created or updated
3. Serializers have been created for the UserProfile model in `api/serializers.py`
4. The user_profile view has been updated to handle both GET and PUT requests in `api/views.py`
5. The URL for the user_profile view is already defined in `api/urls.py`
6. Avatar images are stored in Cloudinary using CloudinaryField

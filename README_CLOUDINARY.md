# Cloudinary Integration for Avatar Storage

This document describes the implementation of Cloudinary for storing user avatar images in the rice_disease_backend project.

## Overview

The UserProfile model has been updated to store avatar images in Cloudinary, a cloud-based image and video management service. This provides several benefits:
1. Images are stored in the cloud, reducing server storage requirements
2. Automatic image optimization and transformation
3. Fast delivery through a global CDN
4. Backup and redundancy for uploaded images

## Implementation Details

The following changes were made to implement Cloudinary avatar storage:

1. **Installed Required Packages**
   ```
   pip install cloudinary django-cloudinary-storage
   ```

2. **Updated Django Settings**
   Added Cloudinary configuration to `settings.py`:
   ```python
   # Add Cloudinary apps to INSTALLED_APPS
   INSTALLED_APPS = [
       # ... existing apps
       'cloudinary',
       'cloudinary_storage',
   ]

   # Cloudinary settings
   CLOUDINARY_STORAGE = {
       'CLOUD_NAME': 'your-cloud-name',
       'API_KEY': 'your-api-key',
       'API_SECRET': 'your-api-secret',
   }

   # Use Cloudinary for media storage
   DEFAULT_FILE_STORAGE = 'cloudinary_storage.storage.MediaCloudinaryStorage'
   ```

3. **Modified UserProfile Model**
   Updated the avatar field in the UserProfile model to use CloudinaryField:
   ```python
   from cloudinary.models import CloudinaryField

   class UserProfile(models.Model):
       # ... other fields
       avatar = CloudinaryField('image', folder='avatars', blank=True, null=True)
   ```

4. **Created and Applied Migrations**
   ```
   python manage.py makemigrations api
   python manage.py migrate
   ```

5. **Updated Documentation**
   Added Cloudinary integration information to the README_USER_PROFILE.md file.

6. **Created Test Script**
   Enhanced the test_user_profile_api.py script to test avatar upload to Cloudinary.

## Configuration

Before using the application, you need to replace the placeholder Cloudinary credentials in `settings.py` with your actual Cloudinary credentials:

```python
CLOUDINARY_STORAGE = {
    'CLOUD_NAME': 'your-cloud-name',  # Replace with your cloud name
    'API_KEY': 'your-api-key',        # Replace with your API key
    'API_SECRET': 'your-api-secret',  # Replace with your API secret
}
```

You can obtain these credentials by signing up for a Cloudinary account at https://cloudinary.com/.

## Testing

The enhanced test script (test_user_profile_api.py) includes functionality to test avatar upload to Cloudinary. It:
1. Creates a test image
2. Uploads it as an avatar
3. Verifies the upload was successful
4. Cleans up the test image

To run the test:
```
python test_user_profile_api.py
```

## Avatar URLs

When retrieving a user profile, the avatar URL will be a Cloudinary URL that looks like:
```
https://res.cloudinary.com/your-cloud-name/image/upload/v1234567890/avatars/user_avatar.jpg
```

This URL can be used directly in image tags or as a background image in CSS.
# User Profile Fix

This document describes the fix for the "User has no profile" error that was occurring when accessing the user profile API endpoint.

## Issue Description

When accessing the `/api/auth/profile/` endpoint, the following error was occurring:

```
Internal Server Error: /api/auth/profile/
Traceback (most recent call last):
  ...
  File "C:\rice_disease_backend\api\views.py", line 74, in user_profile
    profile = user.profile
              ^^^^^^^^^^^^
django.contrib.auth.models.User.profile.RelatedObjectDoesNotExist: User has no profile.
```

This error occurred because some users in the system did not have associated UserProfile objects. This could happen for users that were created before the UserProfile model was added to the system.

## Solution

The following changes were made to fix the issue:

1. **Modified the user_profile view to handle missing profiles**

   In `api/views.py`, both the GET and PUT methods were updated to use `get_or_create` to ensure that all users have profiles when accessing the profile endpoint:

   ```python
   # In the GET method
   profile, created = UserProfile.objects.get_or_create(user=user)
   
   # In the PUT method
   profile, created = UserProfile.objects.get_or_create(user=user)
   ```

2. **Updated the save_user_profile signal handler**

   In `api/models.py`, the `save_user_profile` signal handler was modified to handle cases where a user doesn't have a profile:

   ```python
   @receiver(post_save, sender=User)
   def save_user_profile(sender, instance, **kwargs):
       # Only save the profile if it exists
       try:
           instance.profile.save()
       except UserProfile.DoesNotExist:
           # Create a profile if it doesn't exist
           UserProfile.objects.create(user=instance)
   ```

## Testing

A test script (`test_profile_fix.py`) was created to verify that the fix works correctly. The script:

1. Logs in with an existing user
2. Gets the user's profile data
3. Prints the profile data if successful

To run the test script:

```
python test_profile_fix.py
```

## Conclusion

These changes ensure that all users have profiles when accessing the profile endpoint, even if they were created before the UserProfile model was added to the system. The "User has no profile" error should no longer occur.
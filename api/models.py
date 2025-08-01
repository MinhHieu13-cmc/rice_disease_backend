from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver
from cloudinary.models import CloudinaryField

# Create your models here.

class BenhLua(models.Model):
    ten_benh = models.CharField(max_length=100, unique=True)
    mo_ta = models.TextField()
    giai_phap = models.TextField()

    def __str__(self):
        return self.ten_benh

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    full_name = models.CharField(max_length=100, blank=True, null=True)
    avatar = CloudinaryField('image', folder='avatars', blank=True, null=True)

    def __str__(self):
        return f"{self.user.username}'s profile"

class PredictionHistory(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='predictions')
    image = CloudinaryField('image', folder='predictions')
    disease_name = models.CharField(max_length=100)
    disease_name_en = models.CharField(max_length=100)
    confidence = models.FloatField()
    description = models.TextField(blank=True, null=True)
    solution = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username}'s prediction of {self.disease_name} on {self.created_at}"

    class Meta:
        ordering = ['-created_at']

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        UserProfile.objects.create(user=instance)

@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    # Only save the profile if it exists
    try:
        instance.profile.save()
    except UserProfile.DoesNotExist:
        # Create a profile if it doesn't exist
        UserProfile.objects.create(user=instance)

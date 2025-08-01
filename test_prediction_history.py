from django.test import TestCase
from django.contrib.auth.models import User
from api.models import PredictionHistory
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework.authtoken.models import Token
import os
import base64

class PredictionHistoryTest(TestCase):
    def setUp(self):
        # Create a test user
        self.user = User.objects.create_user(
            username='testuser',
            password='testpassword',
            email='test@example.com'
        )
        # Create a token for the user
        self.token = Token.objects.create(user=self.user)
        # Set up the API client
        self.client = APIClient()
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {self.token.key}')

    def test_prediction_history_includes_all_fields(self):
        # Get the path to a test image
        current_dir = os.path.dirname(os.path.abspath(__file__))
        test_image_path = os.path.join(current_dir, 'temp.jpg')

        # Check if the test image exists
        if not os.path.exists(test_image_path):
            self.fail(f"Test image not found at {test_image_path}")

        # Open the image file
        with open(test_image_path, 'rb') as image_file:
            # Make a prediction request
            response = self.client.post(
                '/api/du_doan_anh/',
                {'image': image_file},
                format='multipart'
            )

        # Check if the prediction was successful
        self.assertEqual(response.status_code, 200)

        # Get the prediction history
        prediction_history = PredictionHistory.objects.filter(user=self.user).first()

        # Check if the prediction history includes all required fields
        self.assertIsNotNone(prediction_history)
        self.assertIsNotNone(prediction_history.image)
        self.assertIsNotNone(prediction_history.disease_name)
        self.assertIsNotNone(prediction_history.confidence)
        self.assertIsNotNone(prediction_history.description)
        self.assertIsNotNone(prediction_history.solution)

        # Print the prediction history details for verification
        print(f"Prediction History Details:")
        print(f"Disease Name: {prediction_history.disease_name}")
        print(f"Confidence: {prediction_history.confidence}")
        print(f"Description: {prediction_history.description}")
        print(f"Solution: {prediction_history.solution}")

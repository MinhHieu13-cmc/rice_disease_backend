import requests
import os
import json
from PIL import Image

# Base URL for the API
BASE_URL = "http://192.168.30.32:8000/"

def test_prediction_api():
    # Step 1: Login to get authentication token
    login_url = f"{BASE_URL}/api/auth/login/"
    login_data = {
        "username": "testuser",  # Replace with a valid username
        "password": "testpassword"  # Replace with a valid password
    }
    
    login_response = requests.post(login_url, data=login_data)
    if login_response.status_code != 200:
        print(f"Login failed: {login_response.text}")
        return
    
    token = login_response.json().get('token')
    if not token:
        print("No token received")
        return
    
    print(f"Successfully logged in with token: {token}")
    
    # Step 2: Make a prediction
    prediction_url = f"{BASE_URL}/api/du_doan_anh/"
    headers = {
        "Authorization": f"Token {token}"
    }
    
    # Use a test image file
    image_path = "temp.jpg"  # Replace with a valid image path
    if not os.path.exists(image_path):
        print(f"Image file not found: {image_path}")
        return
    
    with open(image_path, 'rb') as img:
        files = {'image': img}
        prediction_response = requests.post(prediction_url, headers=headers, files=files)
    
    if prediction_response.status_code != 200:
        print(f"Prediction failed: {prediction_response.text}")
        return
    
    prediction_data = prediction_response.json()
    print("Prediction response:")
    print(json.dumps(prediction_data, indent=2))
    
    # Step 3: Verify that prediction_id is included in the response
    if 'prediction_id' in prediction_data:
        print(f"Success! Prediction ID is included in the response: {prediction_data['prediction_id']}")
    else:
        print("Error: Prediction ID is not included in the response")
    
    # Step 4: Verify that prediction_created_at is included in the response
    if 'prediction_created_at' in prediction_data:
        print(f"Success! Prediction creation timestamp is included in the response: {prediction_data['prediction_created_at']}")
    else:
        print("Error: Prediction creation timestamp is not included in the response")
    
    # Step 5: Get prediction history to verify the prediction was saved
    history_url = f"{BASE_URL}/api/prediction-history/"
    history_response = requests.get(history_url, headers=headers)
    
    if history_response.status_code != 200:
        print(f"Failed to get prediction history: {history_response.text}")
        return
    
    history_data = history_response.json()
    print("\nPrediction history:")
    print(json.dumps(history_data[:1], indent=2))  # Show only the most recent prediction
    
    # Step 6: Verify that the prediction is in the history
    if history_data and history_data[0]['id'] == prediction_data.get('prediction_id'):
        print("Success! The prediction is correctly saved in the history")
    else:
        print("Error: The prediction is not found in the history or IDs don't match")

if __name__ == "__main__":
    test_prediction_api()
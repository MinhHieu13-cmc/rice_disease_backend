# Prediction History Connection

This document describes the implementation of connecting the image prediction API with the prediction history functionality.

## Overview

The image prediction API (`du_doan_anh`) has been updated to include a reference to the prediction history record in its response. This allows clients to easily connect a prediction with its history record and potentially navigate to it or display it.

## Implementation Details

The following changes were made:

1. **Modified the `du_doan_anh` view**
   - Changed `PredictionHistory.objects.create()` to store the result in a variable called 'prediction'
   - Added 'prediction_id' and 'prediction_created_at' fields to the response, using the values from the prediction object

## API Response

The `du_doan_anh` API now returns the following fields in its response:

```json
{
  "label": "Disease name in Vietnamese",
  "confidence": 0.95,
  "mo_ta": "Disease description",
  "giai_phap": "Solution for the disease",
  "image_url": "https://res.cloudinary.com/your-cloud-name/image/upload/v1234567890/predictions/image.jpg",
  "prediction_id": 123,
  "prediction_created_at": "2023-07-17T12:34:56.789Z"
}
```

The `prediction_id` field can be used to reference the specific prediction in the prediction history, and the `prediction_created_at` field provides the timestamp when the prediction was created.

## Testing

A test script (`test_prediction_api.py`) has been created to verify that the changes work as expected. The script:

1. Logs in to get an authentication token
2. Makes a prediction request with a test image
3. Verifies that the `prediction_id` and `prediction_created_at` fields are included in the response
4. Gets the prediction history to verify that the prediction was saved
5. Verifies that the prediction ID in the response matches the ID in the history

To run the test script:

```bash
python test_prediction_api.py
```

Before running the script, make sure to:
1. Replace the username and password with valid credentials
2. Replace the image path with a valid image file
3. Start the Django development server (`python manage.py runserver`)

## Client Integration

Clients can now use the `prediction_id` field to:
1. Display a link to the prediction history record
2. Navigate to a detailed view of the prediction
3. Associate the prediction with other data in the application

This enhances the user experience by providing a clear connection between the prediction and its history record.
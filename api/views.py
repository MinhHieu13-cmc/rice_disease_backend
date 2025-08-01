from django.shortcuts import render

# Create your views here.
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token
from .models import BenhLua, UserProfile, PredictionHistory
from .serializers import BenhLuaSerializer, UserSerializer, RegisterSerializer, LoginSerializer, UserProfileUpdateSerializer, PredictionHistorySerializer
@api_view(['GET'])
def du_doan_benh(request):
    return Response({"message": "Django backend hoạt động OK!"})


@api_view(['POST'])
def lay_thong_tin_benh(request):
    ten_benh = request.data.get('ten_benh')
    if not ten_benh:
        return Response({'error': 'Thiếu tên bệnh'}, status=status.HTTP_400_BAD_REQUEST)

    try:
        benh = BenhLua.objects.get(ten_benh__iexact=ten_benh)
        serializer = BenhLuaSerializer(benh)
        return Response(serializer.data)
    except BenhLua.DoesNotExist:
        return Response({'error': 'Không tìm thấy bệnh'}, status=status.HTTP_404_NOT_FOUND)


@api_view(['POST'])
@permission_classes([AllowAny])
def register(request):
    serializer = RegisterSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        token, created = Token.objects.get_or_create(user=user)
        return Response({
            'user': UserSerializer(user).data,
            'token': token.key
        }, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([AllowAny])
def login(request):
    serializer = LoginSerializer(data=request.data)
    if serializer.is_valid():
        username = serializer.validated_data['username']
        password = serializer.validated_data['password']
        user = authenticate(username=username, password=password)

        if user:
            token, created = Token.objects.get_or_create(user=user)
            return Response({
                'user': UserSerializer(user).data,
                'token': token.key
            })
        return Response({'error': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT'])
@permission_classes([IsAuthenticated])
def user_profile(request):
    user = request.user

    if request.method == 'GET':
        # Get or create profile for the user
        profile, created = UserProfile.objects.get_or_create(user=user)
        serializer = UserSerializer(user)
        return Response(serializer.data)

    elif request.method == 'PUT':
        # Get or create profile for the user
        profile, created = UserProfile.objects.get_or_create(user=user)
        serializer = UserProfileUpdateSerializer(profile, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            # Return the updated user data including profile
            user_serializer = UserSerializer(user)
            return Response(user_serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'DELETE'])
@permission_classes([IsAuthenticated])
def prediction_history(request):
    """
    GET: Get the list of predicted photos for the authenticated user
    DELETE: Delete all prediction history for the authenticated user
    """
    user = request.user

    if request.method == 'GET':
        predictions = PredictionHistory.objects.filter(user=user)
        serializer = PredictionHistorySerializer(predictions, many=True)
        return Response(serializer.data)

    elif request.method == 'DELETE':
        predictions = PredictionHistory.objects.filter(user=user)
        predictions.delete()
        return Response({"message": "All prediction history deleted successfully"}, status=status.HTTP_200_OK)


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_prediction(request, prediction_id):
    """
    Delete a specific prediction history record by ID
    """
    try:
        prediction = PredictionHistory.objects.get(id=prediction_id, user=request.user)
        prediction.delete()
        return Response({"message": "Prediction deleted successfully"}, status=status.HTTP_200_OK)
    except PredictionHistory.DoesNotExist:
        return Response({"error": "Prediction not found or you don't have permission to delete it"}, 
                        status=status.HTTP_404_NOT_FOUND)

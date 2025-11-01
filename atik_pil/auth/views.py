from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from django.contrib.auth import get_user_model
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from rest_framework_simplejwt.tokens import RefreshToken
from .serializers import RegisterSerializer, UserSerializer, CustomTokenObtainPairSerializer
import logging

logger = logging.getLogger(__name__)

User = get_user_model()

class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer

class RegisterView(APIView):
    permission_classes = (permissions.AllowAny,)
    
    def post(self, request):
        logger.info(f"Register backend gelen veri: {request.data}")
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            data = UserSerializer(user).data
            return Response({"user": data}, status=status.HTTP_201_CREATED)
        else:
            error_detail = serializer.errors
            print(f"Register validation errors: {error_detail}")  # Geçici log, production'da kaldır
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
class CustomTokenRefreshView(TokenRefreshView):
    def post(self, request, *args, **kwargs):
        logger.warning(f"Refresh attempt with token: {request.data.get('refresh', 'MISSING')[:20]}...")  # Security: token'ı kısalt
        response = super().post(request, *args, **kwargs)
        if response.status_code == 401:
            logger.error("Refresh failed: Invalid or missing refresh token")
            return Response({"detail": "Refresh token geçersiz veya mevcut değil. Lütfen tekrar giriş yapın."}, status=status.HTTP_401_UNAUTHORIZED)
        return response
    
class LogoutView(APIView):
    permission_classes = (permissions.IsAuthenticated,)

    def post(self, request):
        try:
            refresh_token = request.data["refresh"]
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response(status=status.HTTP_205_RESET_CONTENT)
        except Exception as e:
            return Response({"detail": "Geçersiz token veya token zaten iptal edilmiş."}, status=status.HTTP_400_BAD_REQUEST)

class UserDetailView(APIView):
    permission_classes = (permissions.IsAuthenticated,)
    
    def get(self, request):
        serializer = UserSerializer(request.user)
        logger.info(f"User detail fetched for user_id: {request.user.user_id}")
        return Response(serializer.data, status=status.HTTP_200_OK)
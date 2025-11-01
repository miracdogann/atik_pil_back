from django.urls import path
from .views import RegisterView, LogoutView,CustomTokenObtainPairView,UserDetailView,CustomTokenRefreshView
from rest_framework_simplejwt.views import  TokenRefreshView

urlpatterns = [
    path("register/", RegisterView.as_view(), name="auth_register"),
    path("token/", CustomTokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("token/refresh/", CustomTokenRefreshView.as_view(), name="token_refresh"),
    path("logout/", LogoutView.as_view(), name="auth_logout"),
    path('user/', UserDetailView.as_view(), name='user_detail'),  # <-- YENİ: /api/auth/user/
]

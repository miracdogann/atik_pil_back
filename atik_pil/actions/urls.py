from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import RewardListView, UserRewardCreateView  # views.py'den import

# Router ile otomatik URL'ler oluştur
router = DefaultRouter()
router.register(r'rewards', RewardListView, basename='rewards')  # GET /actions/rewards/
router.register (r'user-rewards', UserRewardCreateView, basename='user-rewards')  # POST /actions/user-rewards/

urlpatterns = [
    path('', include(router.urls)),  # Ana path: /api/actions/
]
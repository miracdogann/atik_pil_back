from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import RewardListView, UserRewardCreateView  ,KurumlarViewSet,BatterydeliveryViewSet

# Router ile otomatik URL'ler oluştur
router = DefaultRouter()
router.register(r'rewards', RewardListView, basename='rewards')  # GET /actions/rewards/
router.register (r'user-rewards', UserRewardCreateView, basename='user-rewards')  # POST /actions/user-rewards/
router.register(r'pil-teslim-noktalari', KurumlarViewSet, basename='points')  # GET /actions/rewards/
router.register(r'pil-teslimleri', BatterydeliveryViewSet, basename='deliveries')  # YENİ EK: POST /actions/pil-teslimleri/

urlpatterns = [
    path('', include(router.urls)),  # Ana path: /api/actions/
]
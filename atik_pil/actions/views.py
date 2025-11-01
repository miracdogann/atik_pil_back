from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.utils import timezone
from ..models import Reward, UserReward  # <-- models.py'den import (Reward, UserReward)
from .serializers import RewardSerializer, UserRewardSerializer

class RewardListView(viewsets.ReadOnlyModelViewSet):
    """
    Reward listesi için read-only view (GET /actions/rewards/).
    """
    queryset = Reward.objects.all().order_by('reward_name')  # Sıralı liste
    serializer_class = RewardSerializer
    permission_classes = [IsAuthenticated]  # Opsiyonel: Auth isteğe bağlı, ama güvenli

class UserRewardCreateView(viewsets.ModelViewSet):
    """
    UserReward create için view (POST /actions/user-rewards/).
    """
    queryset = UserReward.objects.all()
    serializer_class = UserRewardSerializer
    permission_classes = [IsAuthenticated]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(user=request.user)  # User'ı token'dan otomatik set et
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)

    def list(self, request, *args, **kwargs):
        # Opsiyonel: Kullanıcının mevcut order'larını listele
        queryset = self.filter_queryset(self.get_queryset().filter(user=request.user))
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)
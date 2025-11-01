from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.utils import timezone
from ..models import Reward, UserReward ,Kurumlar,Batterydelivery
from .serializers import RewardSerializer, UserRewardSerializer,KurumlarSerializer,BatterydeliverySerializer
from django.db import transaction  # YENİ EK: Atomic transaction için
class RewardListView(viewsets.ReadOnlyModelViewSet):
    """
    Reward listesi için read-only view (GET /actions/rewards/).
    """
    queryset = Reward.objects.all().order_by('reward_name')  # Sıralı liste
    serializer_class = RewardSerializer
    permission_classes = [IsAuthenticated]  # Opsiyonel: Auth isteğe bağlı, ama güvenli

class UserRewardCreateView(viewsets.ModelViewSet):
    queryset = UserReward.objects.all()
    serializer_class = UserRewardSerializer
    permission_classes = [IsAuthenticated]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        # Puan kontrolü ve düşürme (güvenli)
        reward = serializer.validated_data['reward']
        if request.user.point < reward.point:
          return Response({"error": "Yetersiz puan."}, status=status.HTTP_400_BAD_REQUEST)
        request.user.point -= reward.point
        request.user.save(update_fields=['point'])

        instance = serializer.save(user=request.user, status='siparis_alindi')  # <-- Default status
        data = serializer.data
        data['updated_point'] = request.user.point  # Güncel puanı dön
        return Response(data, status=status.HTTP_201_CREATED)

    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset().filter(user=request.user))
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)
class KurumlarViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Kurumlar.objects.all()
    serializer_class = KurumlarSerializer  # Ekleyin

    def get_queryset(self):
        queryset = super().get_queryset()
        city = self.request.query_params.get('city')
        if city:
            queryset = queryset.filter(city__icontains=city)
        # Benzer district, type...
        return queryset.order_by('kurum_name')
    
class BatterydeliveryViewSet(viewsets.ModelViewSet):
    """
    Batterydelivery create için view (POST /actions/pil-teslimleri/).
    List: Kullanıcının teslimlerini getir.
    """
    queryset = Batterydelivery.objects.all()
    serializer_class = BatterydeliverySerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        # List'te sadece authenticated user'ın deliveries'ini getir
        return self.queryset.filter(user=self.request.user).order_by('-delivery_date')

    def create(self, request, *args, **kwargs):
        # Serializer validation
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        # Otomatik set: user, delivery_date, approvals
        serializer.save(
            user=request.user,  # Auth'dan
            delivery_date=timezone.now(),
            kurum_onay_durumu='beklemede',
            admin_onay_durumu='beklemede'
        )
        
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)

    def perform_update(self, serializer):
        # Update'te approvals'ı sadece staff/admin güncellesin (opsiyonel extension)
        super().perform_update(serializer)



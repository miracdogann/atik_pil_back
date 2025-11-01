from rest_framework import serializers
from ..models import Reward, UserReward  # <-- models.py'den import
from django.utils import timezone
class RewardSerializer(serializers.ModelSerializer):
    """
    Reward serializer (list for frontend).
    """
    class Meta:
        model = Reward
        fields = '__all__'  # Tüm field'lar (image_url, point, etc.)
        read_only_fields = ['reward_id', 'created_at', 'updated_at']  # ID ve tarihler readonly

class UserRewardSerializer(serializers.ModelSerializer):
    """
    UserReward serializer (create order).
    """
    user = serializers.PrimaryKeyRelatedField(read_only=True)  # User token'dan otomatik
    reward = serializers.PrimaryKeyRelatedField(queryset=Reward.objects.all(), write_only=True)  # Reward ID al, name göster
    reward_name = serializers.CharField(source='reward.reward_name', read_only=True)  # Read-only reward name

    class Meta:
        model = UserReward
        fields = ['user', 'reward', 'reward_name', 'adress', 'status', 'total_point', 'order_date']
        read_only_fields = ['user', 'status', 'total_point', 'order_date', 'reward_name']  # Backend set eder

    def create(self, validated_data):
        reward = validated_data['reward']
        validated_data['status'] = 'pending'  # Varsayılan status
        validated_data['total_point'] = reward.point  # Reward point'ini set et
        validated_data['order_date'] = timezone.now()  # Otomatik tarih
        validated_data['user'] = self.context['request'].user  # Token'dan user set et
        return super().create(validated_data)
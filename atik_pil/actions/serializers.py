from rest_framework import serializers
from ..models import Reward, UserReward, Kurumlar, Batterydelivery
from django.utils import timezone
import re  # Validation için

class RewardSerializer(serializers.ModelSerializer):
    """
    Reward serializer (list for frontend).
    """
    class Meta:
        model = Reward
        fields = '__all__'  # Tüm field'lar (image_url, point, etc.)
        read_only_fields = ['reward_id', 'created_at', 'updated_at']  # ID ve tarihler readonly

class UserRewardSerializer(serializers.ModelSerializer):
    user = serializers.PrimaryKeyRelatedField(read_only=True)
    reward = serializers.PrimaryKeyRelatedField(queryset=Reward.objects.all(), write_only=True)
    reward_name = serializers.CharField(source='reward.reward_name', read_only=True)

    class Meta:
        model = UserReward
        fields = ['user', 'reward', 'reward_name', 'adress', 'status', 'total_point', 'order_date']
        read_only_fields = ['user', 'total_point', 'order_date', 'reward_name']

    def create(self, validated_data):
        reward = validated_data['reward']
        validated_data['status'] = 'siparis_alindi'  # <-- Default status
        validated_data['total_point'] = reward.point
        validated_data['order_date'] = timezone.now()
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)
class KurumlarSerializer(serializers.ModelSerializer):
    """
    Kurumlar modeli için serializer.
    - Tüm field'lar dahil, ama hassas olanlar (created_at, updated_at, id) read-only.
    - Validation: occupancy 0-100 arası, telefon formatı (opsiyonel regex).
    - Frontend uyumlu: Null değerler için default 'N/A' veya boş string.
    """
    
    class Meta:
        model = Kurumlar
        fields = '__all__'  # Tüm field'lar: kurum_id, name, address, type, phone, city, district, occupancy, dates, lat/lng
        read_only_fields = [
            'kurum_id',  # Otomatik ID, güncellenemez
            'created_at', 'updated_at'  # Tarihler backend otomatik
        ]
        extra_kwargs = {
            'kurum_adress': {'required': False, 'allow_blank': True},
            'kurum_telefon': {'required': False, 'allow_blank': True},
            'latitude': {'required': False},
            'longitude': {'required': False},
            'occupancy': {'required': False, 'min_value': 0, 'max_value': 100},  # Doluluk %0-100
        }

    def validate_kurum_telefon(self, value):
        """
        Telefon validation: Basit regex (TR format: 0(5XX) XXX XX XX)
        """
        if value:
            pattern = r'^0[1-9]\d{10}$|^(\+90)?[1-9]\d{9}$'
            if not re.match(pattern, str(value)):
                raise serializers.ValidationError(
                    ("Geçersiz telefon numarası. Örnek: 05551234567")
                )
        return value

    def validate_occupancy(self, value):
        """
        Doluluk validation: 0-100 arası integer
        """
        if value is not None and (value < 0 or value > 100):
            raise serializers.ValidationError(
                ("Doluluk oranı 0-100 arası olmalıdır.")
            )
        return value

    def to_representation(self, instance):
        """
        Serializer output'unda null değerleri frontend için temizle (N/A veya boş).
        """
        data = super().to_representation(instance)
        # Null-safe: Boş alanları 'N/A' yap (frontend'de gösterim için)
        for field in ['kurum_name', 'kurum_adress', 'kurum_type', 'kurum_telefon', 'city', 'district']:
            if data.get(field) is None:
                data[field] = 'N/A'
        # Occupancy null ise 0 yap
        if data.get('occupancy') is None:
            data['occupancy'] = 0
        return data

class BatterydeliverySerializer(serializers.ModelSerializer):
    """
    Batterydelivery serializer (create delivery).
    - Input: image_url, quantity, description, kurum_id (kurum FK).
    - Auto: user (token'dan), dates, approvals.
    - Validation: quantity >0, description max 500 char.
    """
    # Write-only: Kurum ID al, name oku
    kurum_id = serializers.PrimaryKeyRelatedField(queryset=Kurumlar.objects.all(), source='kurum', write_only=True)
    kurum_name = serializers.CharField(source='kurum.kurum_name', read_only=True)  # Read-only name
    user = serializers.PrimaryKeyRelatedField(read_only=True)  # Token'dan auto
    kurum = KurumlarSerializer(read_only=True)  # Nested tam kurum detayları (name, address, phone, city, district vs.)

    class Meta:
        model = Batterydelivery
        fields = [
            'delivery_id', 'user', 'kurum_id', 'kurum_name', 'kurum', 'delivery_date',  # 'kurum' nested eklendi
            'image_url', 'quantity', 'description', 'kurum_onay_durumu', 'admin_onay_durumu'
        ]
        read_only_fields = [
            'delivery_id', 'user', 'delivery_date', 'kurum_onay_durumu', 'admin_onay_durumu', 
            'kurum_name', 'kurum'  # 'kurum' read-only eklendi
        ]

    def validate_quantity(self, value):
        if value is None or value <= 0:
            raise serializers.ValidationError("Adet 1'den büyük olmalıdır.")
        return value

    def validate_description(self, value):
        if value and len(value) > 500:
            raise serializers.ValidationError("Açıklama maksimum 500 karakter olmalıdır.")
        return value

    def validate_image_url(self, value):
        if not value:
            raise serializers.ValidationError("Fotoğraf URL'i zorunludur.")
        # Düzeltildi: Cloudinary URL pattern'i[](https://res.cloudinary.com/...)
        if not re.match(r'^https://res\.cloudinary\.com/.*', str(value)):
            raise serializers.ValidationError("Geçersiz Cloudinary URL formatı.")
        return value

    def create(self, validated_data):
        # Backend auto-set'ler zaten view'da yapılıyor, serializer sadece validation
        return super().create(validated_data)
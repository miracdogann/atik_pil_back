from rest_framework import serializers
from .models import *

class kurumlarSerializer(serializers.ModelSerializer):
    class Meta:
        model = Kurumlar
        fields = '__all__'

class StaffSerializer(serializers.ModelSerializer):
    class Meta:
        model = Staff
        fields = '__all__'

class UsersSerializer(serializers.ModelSerializer):
    class Meta:
        model = Users
        fields = '__all__'

class UserRewardSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserReward
        fields = '__all__'

class BatteryDeliverySerializer(serializers.ModelSerializer):
    class Meta:
        model = Batterydelivery
        fields = '__all__'


class BatteryTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = BatteryType
        fields = '__all__'


class RewardSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reward
        fields = '__all__'


class BatterySizeSerializer(serializers.ModelSerializer):
    class Meta:
        model = BatterySize
        fields = '__all__'


class FeedBbackSerializer(serializers.ModelSerializer):
    class Meta:
        model = FeedBack
        fields = '__all__'

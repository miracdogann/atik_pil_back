from rest_framework import serializers
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.contrib.auth import authenticate
from django.utils.translation import gettext_lazy as _
from django.db import transaction
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    repassword = serializers.CharField(write_only=True)
    
    class Meta:
        model = User
        fields = ("full_name", "e_posta", "phone", "password", "repassword")
        extra_kwargs = {
            'e_posta': {'error_messages': {'unique': 'Bu e-posta zaten kayıtlı.'}},
            'phone': {'error_messages': {'unique': 'Bu telefon numarası zaten kayıtlı.'}},
        }
    
    def validate(self, data):
        if data["password"] != data["repassword"]:
            raise serializers.ValidationError({"non_field_errors": ["Şifreler eşleşmiyor."]})
        
        temp_data = data.copy()
        temp_data.pop("repassword", None)
        temp_data.pop("password", None)

        try:
            validate_password(data["password"], user=User(**temp_data))
        except serializers.ValidationError as e:
            raise serializers.ValidationError({"non_field_errors": [msg for msg in e.messages if 'çok genel' in msg or 'zayıf' in msg] or ['Şifre gereksinimleri karşılanmıyor.']})
        return data
    
    @transaction.atomic
    def create(self, validated_data):
        validated_data.pop("repassword", None)
        password = validated_data.pop("password")
        user = User.objects.create_user(
            e_posta=validated_data["e_posta"], 
            password=password, 
            **{k: v for k, v in validated_data.items() if k in ["full_name", "phone"]}
        )
        return user

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ("user_id", "full_name", "e_posta", "phone", "role", "point", "created_at")
        read_only_fields = ("user_id", "role", "point", "created_at")

class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    username_field = User.USERNAME_FIELD

    def validate(self, attrs):
        authenticate_kwargs = {
            self.username_field: attrs[self.username_field],
            'password': attrs['password']
        }
        try:
            authenticate_kwargs['request'] = self.context['request']
        except KeyError:
            pass

        self.user = authenticate(**authenticate_kwargs)
        if self.user:
            if not self.user.is_active:
                msg = _('User account is disabled.')
                raise serializers.ValidationError(msg)
        else:
            msg = _('No active account found with the given credentials')
            raise serializers.ValidationError(msg)

        return super().validate(attrs)
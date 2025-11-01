from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.forms import UserChangeForm, UserCreationForm
from .models import (
    Users, BatterySize, BatteryType, Batterydelivery, FeedBack, 
    Kurumlar, Reward, Staff, UserReward
)

# Custom form'lar Users için (username hatası önleme)
class CustomUserChangeForm(UserChangeForm):
    class Meta(UserChangeForm.Meta):
        model = Users
        fields = '__all__'

class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = Users
        fields = '__all__'

# Çakışma önleme: Users'ı unregister et
try:
    admin.site.unregister(Users)
except admin.sites.NotRegistered:
    pass

@admin.register(Users)
class CustomUserAdmin(UserAdmin):
    form = CustomUserChangeForm
    add_form = CustomUserCreationForm

    # List view kolonları
    list_display = ['user_id', 'full_name', 'e_posta', 'phone', 'role', 'is_active', 'created_at']
    list_filter = ['role', 'is_active', 'created_at']
    search_fields = ['e_posta', 'full_name', 'phone']
    ordering = ['-created_at']

    # <-- DEĞİŞ: Fieldsets'ten 'created_at' ve 'updated_at' çıkar, readonly_fields'e ekle (salt okunur)
    readonly_fields = ['created_at', 'updated_at']  # <-- EKLE: Non-editable field'lar

    fieldsets = (
        (None, {'fields': ('full_name', 'e_posta', 'password')}),
        ('İletişim', {'fields': ('phone', 'adress')}),
        ('Puan & Rol', {'fields': ('point', 'role')}),
        ('İzinler', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Tarih', {'fields': ('created_at', 'updated_at'), 'classes': ('collapse',)}),  # <-- DEĞİŞ: Tarih grubu, readonly
    )

    add_fieldsets = (
        (None, {'classes': ('wide',), 'fields': ('full_name', 'e_posta', 'phone', 'password1', 'password2')}),
        ('İzinler', {'classes': ('collapse',), 'fields': ('is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Ek Bilgiler', {'classes': ('collapse',), 'fields': ('adress', 'point', 'role')}),
    )

    def get_search_results(self, request, queryset, search_term):
        queryset, use_distinct = super().get_search_results(request, queryset, search_term)
        if search_term:
            queryset |= self.model.objects.filter(e_posta__icontains=search_term)
        return queryset, use_distinct

    # Custom silme (log hatası varsa)
    def delete_model(self, request, queryset):
        n = queryset.count()
        queryset.delete()
        self.message_user(request, f'{n} kullanıcı silindi.', level='success')

    def delete_queryset(self, request, queryset):
        n = queryset.count()
        queryset.delete()
        self.message_user(request, f'{n} kullanıcı silindi.', level='success')

# Diğer Modellerin Admin Sınıfları (Önceki gibi korundu)
@admin.register(BatterySize)
class BatterySizeAdmin(admin.ModelAdmin):
    list_display = ['battery_size_id', 'battery_size']
    search_fields = ['battery_size']

@admin.register(BatteryType)
class BatteryTypeAdmin(admin.ModelAdmin):
    list_display = ['battery_type_id', 'battery_name']
    search_fields = ['battery_name']

@admin.register(Batterydelivery)
class BatterydeliveryAdmin(admin.ModelAdmin):
    list_display = ['delivery_id', 'user', 'kurum', 'delivery_date', 'kurum_onay_durumu', 'admin_onay_durumu']
    list_filter = ['kurum_onay_durumu', 'admin_onay_durumu', 'delivery_date']
    search_fields = ['user__full_name', 'kurum__kurum_name']
    ordering = ['-delivery_date']

@admin.register(FeedBack)
class FeedBackAdmin(admin.ModelAdmin):
    list_display = ['feed_back_id', 'user', 'date']
    list_filter = ['date']
    search_fields = ['user__full_name', 'description']
    ordering = ['-date']

@admin.register(Kurumlar)
class KurumlarAdmin(admin.ModelAdmin):
    list_display = ['kurum_id', 'kurum_name', 'kurum_type', 'city', 'district', 'occupancy']
    list_filter = ['kurum_type', 'city', 'district']
    search_fields = ['kurum_name', 'kurum_adress']
    ordering = ['kurum_name']

@admin.register(Reward)
class RewardAdmin(admin.ModelAdmin):
    list_display = ['reward_id', 'reward_name', 'point', 'stock', 'sponsor']
    list_filter = ['point']
    search_fields = ['reward_name', 'sponsor']

@admin.register(Staff)
class StaffAdmin(admin.ModelAdmin):
    list_display = ['staff', 'kurum', 'created_id']
    list_filter = ['created_id']
    search_fields = ['staff__full_name', 'kurum__kurum_name']
    ordering = ['-created_id']

@admin.register(UserReward)
class UserRewardAdmin(admin.ModelAdmin):
    list_display = ['user', 'reward', 'status', 'total_point', 'order_date']
    list_filter = ['status', 'order_date']
    search_fields = ['user__full_name', 'reward__reward_name']
    ordering = ['-order_date']
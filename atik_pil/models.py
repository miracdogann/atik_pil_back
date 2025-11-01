from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.utils.translation import gettext_lazy as _

class BatterySize(models.Model):
    battery_size_id = models.IntegerField(primary_key=True, verbose_name=_("Battery Size ID"))
    battery_size = models.CharField(max_length=45, blank=True, null=True, verbose_name=_("Battery Size"))

    class Meta:
        managed = True
        db_table = 'battery_size'  # DB tablo adını tam eşleştir (prefix'siz, DB'ye göre ayarla)
        verbose_name = _("Battery Size")
        verbose_name_plural = _("Battery Sizes")

    def __str__(self):
        return f"Size {self.battery_size_id}: {self.battery_size or 'N/A'}"

class BatteryType(models.Model):
    battery_type_id = models.AutoField(primary_key=True, verbose_name=_("Battery Type ID"))
    battery_name = models.CharField(max_length=45, blank=True, null=True, verbose_name=_("Battery Name"))

    class Meta:
        managed = True
        db_table = 'battery_type'  # Tam eşleştir (prefix'siz, DB'ye göre ayarla)
        verbose_name = _("Battery Type")
        verbose_name_plural = _("Battery Types")

    def __str__(self):
        return f"Type {self.battery_type_id}: {self.battery_name or 'N/A'}"

class Batterydelivery(models.Model):
    class OnayDurumu(models.TextChoices):
        BEKLEMEDE = 'beklemede', _('Beklemede')
        ONAYLANDI = 'onaylandi', _('Onaylandı')

    delivery_id = models.AutoField(primary_key=True, verbose_name=_("Delivery ID"))
    user = models.ForeignKey('atik_pil.Users', on_delete=models.DO_NOTHING, blank=True, null=True, verbose_name=_("User"))
    kurum = models.ForeignKey('Kurumlar', on_delete=models.DO_NOTHING, blank=True, null=True, verbose_name=_("Institution"))
    delivery_date = models.DateTimeField(blank=True, null=True, verbose_name=_("Delivery Date"))
    image_url = models.TextField(blank=True, null=True, verbose_name=_("Image URL"))
    quantity = models.IntegerField(blank=True, null=True, verbose_name=_("Quantity"))
    
    # YENİ EK: Açıklama field'ı
    description = models.TextField(blank=True, null=True, max_length=500, verbose_name=_("Description"))

    kurum_onay_durumu = models.CharField(
        max_length=10,
        choices=OnayDurumu.choices,
        default=OnayDurumu.BEKLEMEDE,
        blank=True,
        null=True,
        verbose_name=_("Institution Approval Status"),
        help_text=_("Kurum onay durumu")
    )

    admin_onay_durumu = models.CharField(
        max_length=10,
        choices=OnayDurumu.choices,
        default=OnayDurumu.BEKLEMEDE,
        blank=True,
        null=True,
        verbose_name=_("Admin Approval Status"),
        help_text=_("Admin onay durumu")
    )

    class Meta:
        managed = True
        db_table = 'batterydelivery'  # Tam eşleştir (prefix'siz, DB'ye göre ayarla)
        verbose_name = _("Battery Delivery")
        verbose_name_plural = _("Battery Deliveries")

    def __str__(self):
        return f"Delivery {self.delivery_id} - User: {self.user} - Status: {self.admin_onay_durumu}"
class FeedBack(models.Model):
    feed_back_id = models.AutoField(primary_key=True, verbose_name=_("Feedback ID"))
    user = models.ForeignKey('atik_pil.Users', on_delete=models.DO_NOTHING, blank=True, null=True, verbose_name=_("User"))
    description = models.TextField(blank=True, null=True, verbose_name=_("Description"))
    date = models.DateTimeField(blank=True, null=True, verbose_name=_("Date"))

    class Meta:
        managed = True
        db_table = 'feed_back'  # Tam eşleştir (prefix'siz, DB'ye göre ayarla)
        verbose_name = _("Feedback")
        verbose_name_plural = _("Feedbacks")

    def __str__(self):
        return f"Feedback {self.feed_back_id} - User: {self.user}"

class Kurumlar(models.Model):
    kurum_id = models.AutoField(primary_key=True, verbose_name=_("Institution ID"))
    kurum_name = models.CharField(max_length=45, blank=True, null=True, verbose_name=_("Institution Name"))
    kurum_adress = models.CharField(max_length=45, blank=True, null=True, verbose_name=_("Address"))
    kurum_type = models.CharField(max_length=20, blank=True, null=True, verbose_name=_("Type"))
    kurum_telefon = models.CharField(max_length=45, blank=True, null=True, verbose_name=_("Phone"))
    city = models.CharField(max_length=15, blank=True, null=True, verbose_name=_("City"))
    district = models.CharField(max_length=15, blank=True, null=True, verbose_name=_("District"))
    occupancy = models.IntegerField(blank=True, null=True, verbose_name=_("Occupancy"))
    created_at = models.DateTimeField(blank=True, null=True, verbose_name=_("Created At"))
    updated_at = models.DateTimeField(blank=True, null=True, verbose_name=_("Updated At"))
    latitude = models.FloatField(blank=True, null=True, verbose_name=_("Latitude"))
    longitude = models.FloatField(blank=True, null=True, verbose_name=_("Longitude"))

    class Meta:
        managed = True
        db_table = 'kurumlar'  # Tam eşleştir (prefix'siz, DB'ye göre ayarla)
        verbose_name = _("Institution")
        verbose_name_plural = _("Institutions")

    def __str__(self):
        return f"Institution {self.kurum_id}: {self.kurum_name or 'N/A'} - {self.kurum_type or 'N/A'}"

class Reward(models.Model):
    reward_id = models.AutoField(primary_key=True, verbose_name=_("Reward ID"))
    reward_name = models.CharField(max_length=45, blank=True, null=True, verbose_name=_("Reward Name"))
    description = models.CharField(max_length=85, blank=True, null=True, verbose_name=_("Description"))
    point = models.IntegerField(blank=True, null=True, verbose_name=_("Point"))
    stock = models.CharField(max_length=45, blank=True, null=True, verbose_name=_("Stock"))
    sponsor = models.CharField(max_length=45, blank=True, null=True, verbose_name=_("Sponsor"))
    image_url = models.TextField(blank=True, null=True, verbose_name=_("Image URL"))

    class Meta:
        managed = True
        db_table = 'reward'  # Tam eşleştir (prefix'siz, DB'ye göre ayarla)
        verbose_name = _("Reward")
        verbose_name_plural = _("Rewards")

    def __str__(self):
        return f"Reward {self.reward_id}: {self.reward_name or 'N/A'} - {self.point or 0} points"

class Staff(models.Model):
    kurum = models.ForeignKey(Kurumlar, on_delete=models.DO_NOTHING, blank=True, null=True, verbose_name=_("Institution"))
    staff = models.ForeignKey('atik_pil.Users', on_delete=models.DO_NOTHING, blank=True, null=True, verbose_name=_("Staff"))
    created_id = models.DateTimeField(blank=True, null=True, verbose_name=_("Created ID"))

    class Meta:
        managed = True
        db_table = 'staff'  # Tam eşleştir (prefix'siz, DB'ye göre ayarla)
        verbose_name = _("Staff")
        verbose_name_plural = _("Staffs")

    def __str__(self):
        return f"Staff: {self.staff} - Institution: {self.kurum}"

class UserReward(models.Model):
    class StatusChoices(models.TextChoices):  # <-- YENİ EK: Status choices
        SIPARIS_ALINDI = 'siparis_alindi', _('Sipariş Alındı')
        SIPARIS_GONDERILDI = 'siparis_gonderildi', _('Sipariş Gönderildi')
        SIPARIS_IPTAL_EDILDI = 'siparis_iptal_edildi', _('Sipariş İptal Edildi')
        SIPARIS_TESLIM_EDILDI = 'siparis_teslim_edildi', _('Sipariş Teslim Edildi')

    user = models.ForeignKey('atik_pil.Users', on_delete=models.DO_NOTHING, blank=True, null=True, verbose_name=_("User"))
    reward = models.ForeignKey(Reward, on_delete=models.DO_NOTHING, blank=True, null=True, verbose_name=_("Reward"))
    adress = models.TextField(blank=True, null=True, verbose_name=_("Address"))
    status = models.CharField(
        max_length=25,  # <-- YENİ EK: Max length artırıldı (uzun status isimleri için)
        choices=StatusChoices.choices,  # <-- YENİ EK: Choices eklendi
        default=StatusChoices.SIPARIS_ALINDI,  # <-- YENİ EK: Default 'sipariş alındı'
        verbose_name=_("Status")
    )
    total_point = models.IntegerField(blank=True, null=True, verbose_name=_("Total Point"))
    order_date = models.DateTimeField(blank=True, null=True, verbose_name=_("Order Date"))

    class Meta:
        managed = True
        db_table = 'user_reward'  # Tam eşleştir (prefix'siz, DB'ye göre ayarla)
        verbose_name = _("User Reward")
        verbose_name_plural = _("User Rewards")

    def __str__(self):
        return f"User Reward: {self.user} - {self.reward}"
class CustomUserManager(BaseUserManager):
    """
    "e_posta" alanını unique identifier olarak kullanan özel User Manager.
    """
    def create_user(self, e_posta, password, **extra_fields):
        """
        Normal bir kullanıcı oluşturur.
        """
        if not e_posta:
            raise ValueError('Kullanıcı için e-posta adresi zorunludur')
        
        email = self.normalize_email(e_posta)
        user = self.model(e_posta=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, e_posta, password, **extra_fields):
        """
        Bir süper kullanıcı (admin) oluşturur.
        """
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)
        extra_fields.setdefault('role', Users.RoleChoices.ADMIN)

        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser "is_staff=True" olmalıdır.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser "is_superuser=True" olmalıdır.')

        return self.create_user(e_posta, password, **extra_fields)


class Users(AbstractBaseUser, PermissionsMixin):
    class RoleChoices(models.TextChoices):
        ADMIN = 'admin', _('Admin')
        USER = 'user', _('User')
        STAFF = 'staff', _('Staff')
        KURUM = 'kurum', _('Institution')

    user_id = models.AutoField(primary_key=True, verbose_name=_("User ID"))
    full_name = models.CharField(max_length=45, blank=True, null=True, verbose_name=_("Full Name"))
    
    e_posta = models.EmailField(
        db_column='e-posta', 
        unique=True, 
        max_length=254, 
        verbose_name=_("Email"),
        help_text=_("Kullanıcı girişi için kullanılacak e-posta")
    ) 
    
    phone = models.CharField(
        unique=True,
        max_length=20,
        verbose_name=_("Phone"),
        help_text=_("Unique telefon numarası")
    )
    point = models.IntegerField(
        blank=True, 
        null=True, 
        default=0,
        verbose_name=_("Point"),
        help_text=_("Kullanıcının toplam puanı")
    )
    
    role = models.CharField(
        max_length=15,
        choices=RoleChoices.choices,
        default=RoleChoices.USER,
        verbose_name=_("Role"),
        help_text=_("Kullanıcı rolü")
    )

    adress = models.TextField(
        blank=True, 
        null=True,
        verbose_name=_("Address"),
        help_text=_("Kullanıcı adresi")
    )
    
    created_at = models.DateTimeField(auto_now_add=True, verbose_name=_("Created At"))
    updated_at = models.DateTimeField(auto_now=True, verbose_name=_("Updated At"))

    is_staff = models.BooleanField(default=False, verbose_name=_("Staff Status"))
    is_active = models.BooleanField(default=True, verbose_name=_("Active Status"))
    is_superuser = models.BooleanField(default=False, verbose_name=_("Superuser Status"))

    objects = CustomUserManager()

    USERNAME_FIELD = 'e_posta'
    REQUIRED_FIELDS = ['full_name', 'phone']

    class Meta:
        managed = True
        db_table = 'users'
        verbose_name = _("User")
        verbose_name_plural = _("Users")

    def __str__(self):
        return f"{self.full_name} ({self.e_posta})"
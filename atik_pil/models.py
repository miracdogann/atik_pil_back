from django.db import models
import uuid

class BatterySize(models.Model):
    battery_size_id = models.IntegerField(primary_key=True)
    battery_size = models.CharField(max_length=45, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'battery_size'
    def __str__(self):
        return f"{self.battery_size}"

class BatteryType(models.Model):
    battery_type_id = models.AutoField(primary_key=True)
    battery_name = models.CharField(max_length=45, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'battery_type'

    def __str__(self):
        return f"{self.battery_name}"

class Batterydelivery(models.Model):
    class OnayDurumu(models.TextChoices):
        BEKLEMEDE = 'beklemede', 'Beklemede'
        ONAYLANDI = 'onaylandi', 'Onaylandı'

    delivery_id = models.AutoField(primary_key=True)
    user = models.ForeignKey('Users', models.DO_NOTHING, blank=True, null=True)
    kurum = models.ForeignKey('Kurumlar', models.DO_NOTHING, blank=True, null=True)
    delivery_date = models.DateTimeField(blank=True, null=True)
    image_url = models.TextField(blank=True, null=True)
    quantity = models.IntegerField(blank=True, null=True)

    kurum_onay_durumu = models.CharField(
        max_length=10,
        choices=OnayDurumu.choices,
        default=OnayDurumu.BEKLEMEDE,
        blank=True,
        null=True
    )

    admin_onay_durumu = models.CharField(
        max_length=10,
        choices=OnayDurumu.choices,
        default=OnayDurumu.BEKLEMEDE,
        blank=True,
        null=True
    )

    class Meta:
        managed = False
        db_table = 'batterydelivery'

    def __str__(self):
        return f"Teslimat {self.delivery_id} - {self.user}"


class FeedBack(models.Model):
    feed_back_id = models.AutoField(primary_key=True)
    user = models.ForeignKey('Users', models.DO_NOTHING, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    date = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'feed_back'
    def __str__(self):
        return f"{self.user}"


class Kurumlar(models.Model):
    kurum_id = models.AutoField(primary_key=True)
    kurum_name = models.CharField(max_length=45, blank=True, null=True)
    kurum_adress = models.CharField(max_length=45, blank=True, null=True)
    kurum_type = models.CharField(max_length=20, blank=True, null=True)
    kurum_telefon = models.CharField(max_length=45, blank=True, null=True)
    city = models.CharField(max_length=15, blank=True, null=True)
    district = models.CharField(max_length=15, blank=True, null=True)
    occupancy = models.IntegerField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)
    latitude = models.FloatField(blank=True, null=True)
    longitude = models.FloatField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'kurumlar'

    def __str__(self):
        return f"{self.kurum_name} {self.kurum_id}"

class Reward(models.Model):
    reward_id = models.AutoField(primary_key=True)
    reward_name = models.CharField(max_length=45, blank=True, null=True)
    decsription = models.CharField(max_length=85, blank=True, null=True)
    point = models.IntegerField(blank=True, null=True)
    stock = models.CharField(max_length=45, blank=True, null=True)
    sponsor = models.CharField(max_length=45, blank=True, null=True)
    image_url = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'reward'

    def __str__(self):
        return f"{self.reward_name}"

class Staff(models.Model):
    kurum = models.ForeignKey(Kurumlar, models.DO_NOTHING, blank=True, null=True)
    staff = models.ForeignKey('Users', models.DO_NOTHING, blank=True, null=True)
    created_id = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'staff'

    def __str__(self):
        return f"{self.staff} {self.kurum}"


class UserReward(models.Model):
    user = models.ForeignKey('Users', models.DO_NOTHING, blank=True, null=True)
    reward = models.ForeignKey(Reward, models.DO_NOTHING, blank=True, null=True)
    adress = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=13, blank=True, null=True)
    total_point = models.IntegerField(blank=True, null=True)
    order_date = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'user_reward'

    def __str__(self):
        return f"{self.user} {self.reward}"


class Users(models.Model):
    class RoleChoices(models.TextChoices):
        ADMIN = 'admin', 'Admin'
        USER = 'user', 'User'
        STAFF = 'staff', 'Staff'
        KURUM = 'kurum', 'Kurum'

    user_id = models.AutoField(primary_key=True)
    full_name = models.CharField(max_length=45, blank=True, null=True)
    e_posta = models.CharField(db_column='e-posta', unique=True, max_length=45)
    phone = models.CharField(unique=False, max_length=20)
    point = models.IntegerField(blank=True, null=True)
    
    role = models.CharField(
        max_length=15,
        choices=RoleChoices.choices,
        default=RoleChoices.USER,
        blank=True,
        null=True
    )

    adress = models.TextField(blank=True, null=True)
    password = models.CharField(max_length=256, blank=True, null=True)
    created_at = models.DateTimeField(blank=True, auto_now_add=True)
    updated_at = models.DateTimeField(blank=True, auto_now=True)
    token = models.CharField(max_length=255, blank=True, null=True)
    class Meta:
        managed = True  # dış veritabanından geldiği için otomatik migrate edilmez
        db_table = 'users'

    def generate_token(self):

        if not self.token:
            self.token = str(uuid.uuid4())
            self.save()

    def __str__(self):
        return f"{self.full_name} (Rol: {self.role})"

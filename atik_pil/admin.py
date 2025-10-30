from django.contrib import admin

# Register your models here.
from .models import *

admin.site.register(Users)
admin.site.register(Kurumlar)
admin.site.register(Batterydelivery)
admin.site.register(Reward)
admin.site.register(BatterySize)
admin.site.register(BatteryType)
admin.site.register(FeedBack)
admin.site.register(Staff)
admin.site.register(UserReward)
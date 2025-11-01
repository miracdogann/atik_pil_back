from django.http import HttpResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import *
from .models import *
from django.contrib.auth.hashers import make_password
from django.contrib.auth.hashers import check_password



def homePage(request):
    return HttpResponse("Atık Pil Backend")


@api_view(['GET'])
def PilTeslimNoktaları(request):
    kurumlar = Kurumlar.objects.all()  # Modelden tüm veriyi çek
    serializer = kurumlarSerializer(kurumlar, many=True)  # Serializer'a veriyi ver, çoklu olduğu için many=True
    return Response(serializer.data)  # JSON olarak döner


@api_view(['GET'])
def PilTeslimleri(request):
    pil_teslimleri = Batterydelivery.objects.all()  # Modelden tüm teslimat verilerini çek
    serializer = BatteryDeliverySerializer(pil_teslimleri, many=True)
    return Response (serializer.data)



@api_view(['GET'])
def PilTipleri(request):
    pil_tipleri = BatteryType.objects.all()
    serializer = BatteryTypeSerializer(pil_tipleri, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def Oduller(request):
    oduller = Reward.objects.all()
    serializer = RewardSerializer(oduller, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def Gorevliler(request):
    gorevliler = Staff.objects.all()
    serializer = StaffSerializer(gorevliler, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def users(request):
    users = Users.objects.all()
    serializer = UsersSerializer(users, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def userRewards(request):
    user_rewards = UserReward.objects.all()
    serializer = UserRewardSerializer(user_rewards, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def FeedBacks(request):
    feedbacks = FeedBack.objects.all()
    serializer = FeedBbackSerializer(feedbacks, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def BatterySizes(request):
    battery_sizes = BatterySize.objects.all()
    serializer = BatterySizeSerializer(battery_sizes, many=True)
    return Response(serializer.data)




@api_view(['GET'])
def userInfo(request):
    auth_header = request.headers.get('Authorization')
    print("User info request received with token:", auth_header)
    if not auth_header:
        return Response({"error": "Token gerekli"}, status=401)

    # "Bearer " kısmını çıkar
    try:
        prefix, token = auth_header.split()
        if prefix.lower() != 'bearer':
            return Response({"error": "Geçersiz token formatı"}, status=401)
    except ValueError:
        return Response({"error": "Geçersiz Authorization header"}, status=401)

    try:
        user = Users.objects.get(token=token)
        serializer = UsersSerializer(user)
        return Response(serializer.data, status=200)
    except Users.DoesNotExist:
        return Response({"error": "Kullanıcı bulunamadı"}, status=404)

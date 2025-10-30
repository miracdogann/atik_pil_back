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


@api_view(['POST'])
def LoginUsers(request):
    print("Login request received")
    e_posta = request.data.get('eposta')
    password = request.data.get('password')


    try:

        user = Users.objects.get(e_posta=e_posta)
        serializer = UsersSerializer(user)

        # Şifre kontrolü
        if not check_password(password, user.password):
            print("Şifre yanlış")
            return Response({"error": "Şifre yanlış"}, status=400)

        # Token hiç yoksa üret
        if not user.token:
            user.generate_token()

        return Response({
            "user": serializer.data,
            "token": user.token
        }, status=200)

    except Users.DoesNotExist:
        return Response({"error": "Kullanıcı bulunamadı"}, status=404)

@api_view(['POST'])
def RegisterUsers(request):
    print("Register request received")
    full_name = request.data.get('fullName')
    e_posta = request.data.get('eposta')
    phone = request.data.get('phone')
    password = request.data.get('password')
    repassword = request.data.get('rePassword')

    if not (full_name and e_posta and phone and password and repassword):
        return Response({"error": "Tüm alanlar zorunludur"}, status=400)

    if password != repassword:
        return Response({"error": "Şifreler uyuşmuyor"}, status=400)

    try:
        hashed_password = make_password(password)  # şifreyi hashle
        user = Users.objects.create(
            full_name=full_name,
            e_posta=e_posta,
            phone=phone,
            point=15,  # başlangıç puanı
            adress="",  # varsayılan adres boş
            role='user',  # varsayılan rol
            password=hashed_password  # hashlenmiş şifreyi kaydet
        )
        user.generate_token()
        serializer = UsersSerializer(user)
        return Response({
            "user": serializer.data,
            "token": user.token
        }, status=201)
    except Exception as e:
        return Response({"error": str(e)}, status=500)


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

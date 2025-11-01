from django.urls import path,include
from .views import *

urlpatterns = [
    path('', homePage,name="home-page"),
    path('pil-teslim-noktalari/', PilTeslimNoktaları, name="pil-teslim-noktalari"),
    path("pil-teslimleri/", PilTeslimleri, name="pil-teslimleri"),
    path("pil-tipleri/", PilTipleri, name="pil-tipleri"),
    path("oduller/", Oduller, name="oduller"),
    path("staff/", Gorevliler, name="staff"),
    path("users",users, name="users"), 
    path("user-rewards", userRewards, name="user-rewards"),
    path("feedbacks", FeedBacks, name="feedbacks"),
    path("battery-sizes", BatterySizes, name="battery-sizes"),

    # login ve register  işlemi 
    path("auth/",include("atik_pil.auth.urls")),
    path("actions/",include("atik_pil.actions.urls")),
]

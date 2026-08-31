from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
from .views import Forgot,Hurray

urlpatterns = [
    path('',views.authman,name="homepage"),
    path('logout/',views.Logout,name="logout"),
    path('register/',views.addnew,name="register"),
    path('register/checkstrength',views.wordlist),
    path('reset',Forgot.as_view(),name="password_reset"),
    path('reset/<token>/',Hurray.as_view(),name="password_reset_confirm"),
]
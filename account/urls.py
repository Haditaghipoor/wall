from . import views
from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView

app_name = 'account'

urlpatterns = [
    path('login/',TokenObtainPairView.as_view(),name='login'),
    path('profile/',views.UserView.as_view(),name='profile_view'),
    path('check/token/',views.CheckToken.as_view()),
]

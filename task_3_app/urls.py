from django.urls import path
from .views import home_page, detail_page, cart_page, login_page, sign_up_page, profile_page, logout_command

urlpatterns = [
    path('', home_page, name='home_url'),
    path('detail/<int:pk>', detail_page, name='detail_url'),
    path('cart/', cart_page, name="cart_url"),
    path("login/", login_page, name="login_url"),
    path("sign-up/", sign_up_page, name="sign_up_url"),
    path("profile/", profile_page, name="profile_url"),
    path("logout/", logout_command, name="logout_url"),
]
from django.urls import path
from users.views import profile, logout, login, registration

app_name = 'users'

urlpatterns = [
    path('profile/', profile, name='profile'),
    path('logout/', logout, name='logout'),
    path('login/', login, name='login'),
    path('registration/', registration, name='registration'),
]
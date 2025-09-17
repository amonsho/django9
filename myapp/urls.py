from django.urls import path
from .views import home,register,login,list,delete_user,delete_profil,logout_profil

urlpatterns = [
    path('home/',home,name='home'),
    path('register/',register,name='register'),
    path('login/',login,name='login'),
    path('list/',list,name='list'),
    path('delete_u/<int:id>',delete_user,name='delete_u'),
    path('delete_p/<int:id>',delete_profil,name='delete_p'),
    path('logout_p/',logout_profil,name='logout_p')
]
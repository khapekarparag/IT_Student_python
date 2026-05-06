from django.urls import path 
from . import views


urlpatterns  =[
    path('home/', views.home, name='home'),
    path('addData/', views.addData, name='addData'),
    path('showData/', views.showData, name='showData'),
    path('deleteData/<int:id>',views.deleteData,name='deleteData'),
    path('updateData/<int:id>',views.updateData,name='updatedata'),
    path('registerData/', views.registerData, name='registerData'),
    path('', views.login_user, name='login_user'),
    path('logout_user/', views.logout_user, name='logout_user'),
    path('forgot/', views.forgotPassword, name='forgotPassword')
]
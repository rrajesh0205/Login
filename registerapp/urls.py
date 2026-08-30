from django.urls import path 
from .import views
 
urlpatterns = [
    path('', views.index, name='index'),
    path('login', views.login, name='login'),
    path('register', views.register, name='register'),
    path('test', views.test, name='test'),
    path('logout', views.logout, name='logout'),
    path('scene1', views.scene1, name='scene1'),
    path('scene2', views.scene2, name='scene2'),
    path('scene3', views.scene3, name='scene3'),
    path('scene4', views.scene4, name='scene4'),
    ]

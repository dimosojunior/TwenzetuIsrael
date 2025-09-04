from django.urls import path
from . import views

#app_name = "polls"

urlpatterns = [

    path('AddViewSet/', views.AddViewSet, name='AddViewSet'),

    




]

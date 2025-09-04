from django.urls import path
from . import views

#app_name = "polls"

urlpatterns = [

    path('', views.home, name='home'),
    path('AddBooking/', views.AddBooking, name='AddBooking'),
    path('BookingSummary/', views.BookingSummary, name='BookingSummary'),
    path('AddPost/', views.AddPost, name='AddPost'),
    path('UpdatePost/<int:id>/', views.UpdatePost, name='UpdatePost'),

    path('PostCategoryCreate/', views.PostCategoryCreate, name='PostCategoryCreate'),
    path('UpdatePostCategory/<int:id>/', views.UpdatePostCategory, name='UpdatePostCategory'),

    
    path('GetAllPosts/', views.GetAllPosts, name='GetAllPosts'),
    path('ViewPost/<int:id>/', views.ViewPost, name='ViewPost'),

    path('notifications/', views.notifications, name='notifications'),



]

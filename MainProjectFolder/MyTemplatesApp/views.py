

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Count
from django.contrib import messages
from .models import *

from django.http import HttpResponse
from datetime import datetime, timedelta
#import pyotp
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
import random
import os
from django.http import JsonResponse
from django.db.models import Q
from django.core.paginator import PageNotAnInteger, EmptyPage, Paginator
import requests

from django.contrib import messages
from django.urls import reverse_lazy
from django.views import generic
from django.contrib.messages.views import SuccessMessageMixin
from django.views.generic import CreateView, DetailView, DeleteView, UpdateView, ListView
#---------------------FUNCTION VIEW-------------------------
from rest_framework.decorators import api_view

#------------------------CLASS BASED VIEW-------------------
from rest_framework.views import APIView



from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.views import TokenObtainPairView



import jwt, datetime
from rest_framework.exceptions import AuthenticationFailed


from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated


from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework.decorators import authentication_classes, permission_classes
from rest_framework.authtoken.models import Token
from App.serializers import *


#REST FRAMEWORK
from rest_framework import status
from rest_framework.response import Response

#---------------------FUNCTION VIEW-------------------------
from rest_framework.decorators import api_view

#------------------------CLASS BASED VIEW-------------------
from rest_framework.views import APIView


#------------------------GENERIC VIEWs-------------------
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView


#------------------------ VIEW SETS-------------------
from rest_framework.viewsets import ModelViewSet


#------FILTERS, SEARCH AND ORDERING
from django_filters.rest_framework import DjangoFilterBackend

from rest_framework.filters import SearchFilter,OrderingFilter

#------PAGINATION-------------
from rest_framework.pagination import PageNumberPagination

from django.core.mail import send_mail
from django.conf import settings

from django.core.mail import send_mail
from django.conf import settings
#----------------CREATING A CART------------------------
from rest_framework.mixins import CreateModelMixin, RetrieveModelMixin, DestroyModelMixin
from rest_framework.viewsets import ModelViewSet, GenericViewSet

from App.serializers import *

from drf_yasg.utils import swagger_auto_schema

from rest_framework import generics,status
from rest_framework.decorators import api_view
from django.db.models import Sum
from django.db import transaction

import os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

from .forms import *





def home(request):
    queryset = AllPosts.objects.all(

    ).order_by('-Created')

    category = PostCategory.objects.all(

    ).order_by('-Created')

    context = {
    	"queryset":queryset,
        "category":category,
    }

    return render(request, "MyTemplatesApp/home.html", context)


def AddBooking(request):

    return render(request, "MyTemplatesApp/AddBooking.html")


def BookingSummary(request):

    return render(request, "MyTemplatesApp/BookingSummary.html")






def PostCategoryCreate(request):
    
    form = PostCategoryCreateForm()
    if request.method == "POST":
        Category = request.POST.get('Category')
        form = PostCategoryCreateForm(request.POST or None, files=request.FILES)

        if form.is_valid():
            form.save()
            messages.success(request, f"New Category => {Category} is added")
            return redirect('PostCategoryCreate')

        messages.success(request, f"An error occurred while adding new data")
        return redirect('PostCategoryCreate')


    context ={
        
        "form":form,
        
    }
    
    
        

    return render(request, 'MyTemplatesApp/PostCategoryCreate.html',context)




def UpdatePostCategory(request, id):
    
    x= PostCategory.objects.get(id=id)
    form = PostCategoryCreateForm(instance=x)
    
    if request.method == "POST":
        Category = request.POST.get('Category')
        form = PostCategoryCreateForm(request.POST or None, files=request.FILES, instance=x)

        if form.is_valid():
            form.save()
            messages.success(request, f"Category {Category} was updated successfully")
            return redirect('AllProductsCategory')

        messages.success(request, f"An error occurred while updating data")
        return redirect('UpdatePostCategory',id=id)


    context ={
        
        "form":form,
        "x":x,
        
    }
    
    
        

    return render(request, 'MyTemplatesApp/UpdatePostCategory.html',context)







def AddPost(request):
    
    form = AllPostsCreateForm()
    if request.method == "POST":
        PostTitle = request.POST.get('PostTitle')
        form = AllPostsCreateForm(request.POST or None, files=request.FILES)

        if form.is_valid():
            form.save()
            messages.success(request, f"New Post => {PostTitle} is added")
            return redirect('AddPost')

        messages.success(request, f"An error occurred while adding new data")
        return redirect('AddPost')


    context ={
        
        "form":form,
        
    }
    
    
        

    return render(request, 'MyTemplatesApp/AddPost.html',context)



def UpdatePost(request, id):
	x= AllPosts.objects.get(id=id)
	form = AllPostsCreateForm(instance=x)
	if request.method == "POST":
	    PostTitle = request.POST.get('PostTitle')
	    form = AllPostsCreateForm(request.POST or None, files=request.FILES, instance=x)

	    if form.is_valid():
	        form.save()
	        messages.success(request, f"New Post => {PostTitle} is updated successfully")
	        return redirect('AllPosts')

	    messages.success(request, f"An error occurred while updating data")
	    return redirect('UpdatePost', id=id)


	context ={
	    
	    "form":form,
	    "x":x,
	    
	}
    
    
        

	return render(request, 'MyTemplatesApp/UpdatePost.html',context)





#@login_required(login_url='Mylogin_user')
def GetAllPosts(request):
    # classId_id = request.session.get('classId_id', '')
    # classId_name = request.session.get('classId_name', '')


    # classId = Classes.objects.get(id=id)
    #className = classId_name

    # yearId = Years.objects.get(id=id)
    # yearName = yearId.Year

    

    form = AllPostsSearchForm(request.POST or None)
    # x= datetime.now()
    # current_date = x.strftime('%d-%m-%Y %H:%M')
    

    queryset = AllPosts.objects.all(

            #Status__Status__icontains='Approved'
            # Year__id__icontains = yearId.id,

        ).order_by('-Created')

    JumlaYaZote = AllPosts.objects.all(
            #Status__Status__icontains='Approved'

            # Class__id__icontains = classId_id,
            # Year__id__icontains = yearId.id,

        ).count()


    
    #To SET  PAGINATION IN STOCK LIST PAGE
    paginator = Paginator(queryset,10)
    page = request.GET.get('page')
    try:
        queryset=paginator.page(page)
    except PageNotAnInteger:
        queryset=paginator.page(1)
    except EmptyPage:
        queryset=paginator.page(paginator.num_pages)
    
    form = AllPostsSearchForm(request.POST or None)




    #MWISHO HAP




    context ={
        "queryset":queryset,
        "form":form,
        "page":page,
        "JumlaYaZote":JumlaYaZote,
        
        # "current_date":current_date,
        #"className":className,
    }

    #kwa ajili ya kufilter items and category ktk form
    if request.method == 'POST':

        queryset = AllPosts.objects.filter(
                                        PostTitle__icontains=form['PostTitle'].value(),
                                        #day_is_reached=True
                                        #message_is_sent=False
                                        # Class__id__icontains = classId_id,
                                        # Year__id__icontains = yearId.id,

                                        #last_updated__gte=form['start_date'].value(),
                                        # last_updated__lte=form['end_date'].value()
                                        #last_updated__range=[
                                            #form['start_date'].value(),
                                            #form['end_date'].value()
                                        #]
            ).order_by('-Created')
        

        

                                        
        
        
        #hii ni kwa ajili ya kudownload ile page nzima ya stock endapo mtu akiweka tiki kwenye field export to csv
        if form['export_to_CSV'].value() == True:
            response = HttpResponse(content_type='text/csv')
            response['content-Disposition'] = 'attachment; filename="All Posts.csv"'
            writer = csv.writer(response)
            writer.writerow(['Post Title','Post Description', 'Category', 'PostLocation', 'PostedBy', 'YouTubeLink', 'Created'])
            instance = queryset
            for x in queryset:
                writer.writerow([x.PostTitle,x.PostDescription,x.Category.Category, x.PostLocation,x.PostedBy, x.YouTubeLink, x.Created])
            return response
            #ZINAISHIA HAPA ZA KUDOWNLOAD

            #HII NI CONTEXT KWA AJILI YA KUSEARCH ITEM OR CATEGORY KWENYE FORMYETU
        context ={
        #"QuerySet":QuerySet,
        "form":form,
        "queryset":queryset,
        "page":page,
        "JumlaYaZote":JumlaYaZote,
        
        #"className":className,
    }   

    return render(request, 'MyTemplatesApp/GetAllPosts.html',context)




def ViewPost(request, id):
    queryset = AllPosts.objects.get(id=id)

    
    context ={
        
        "queryset":queryset,
        #"form":form,
    }
    
    
        

    return render(request, 'MyTemplatesApp/ViewPost.html',context)


















#-------------------------CHATGPT--------------------
def notifications(request):
    
    return render(request, 'MyTemplatesApp/notifications.html')




def trips_list(request):
    trips = Trip.objects.filter(published=True).order_by('start_date')
    return render(request, 'MyTemplatesApp/trips_list.html', {'trips': trips})

def trip_detail(request, slug):
    trip = get_object_or_404(Trip, slug=slug, published=True)
    images = trip.images.all()
    return render(request, 'trips/trip_detail.html', {'trip': trip, 'images': images})

@login_required
def book_trip(request, slug):
    trip = get_object_or_404(Trip, slug=slug, published=True)
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.trip = trip
            booking.save()
            # send notification email to admins or trip owner (demo uses console)
            subject = f"New booking for {trip.title}"
            message = f"Booking by {booking.full_name} ({booking.email}) for trip: {trip.title}\nPhone: {booking.phone}\nNotes: {booking.notes}"
            send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [settings.DEFAULT_FROM_EMAIL], fail_silently=True)
            messages.success(request, 'Your booking has been received. We will contact you shortly.')
            return redirect('my_bookings')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        initial = {'email': request.user.email, 'full_name': f'{request.user.first_name} {request.user.last_name}'.strip()}
        form = BookingForm(initial=initial)
    return render(request, 'trips/booking_form.html', {'trip': trip, 'form': form})

@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user)
    return render(request, 'trips/my_bookings.html', {'bookings': bookings})

@login_required
def cancel_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    if booking.status != 'Cancelled':
        booking.status = 'Cancelled'
        booking.save()
        messages.success(request, 'Booking cancelled successfully.')
    else:
        messages.info(request, 'Booking is already cancelled.')
    return redirect('my_bookings')
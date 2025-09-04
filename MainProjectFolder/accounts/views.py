from django.db.models.query import QuerySet
from django.http.response import HttpResponse, HttpResponseRedirect
from django.shortcuts import render, redirect, reverse, get_object_or_404

from django.contrib import messages
from django.urls import reverse_lazy
from django.views import generic
from django.contrib.messages.views import SuccessMessageMixin
from django.views.generic import CreateView, FormView, DetailView, DeleteView, UpdateView, ListView

from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import UserCreationForm
from django.http import JsonResponse
from django.db.models import Q
import datetime
from django.core.mail import send_mail
from django.conf import settings

from App.models import *
from MyTemplatesApp.forms import *

from django.core.mail import send_mail
from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User, auth


# Create your views here.

def signup(request):
    if request.method == 'POST':
        # Fetch data
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '').strip()
        password2 = request.POST.get('password2', '').strip()
        phone = request.POST.get('phone', '').strip()
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        location = request.POST.get('location', '').strip()

        # Check if any field is empty
        if not all([username, email, password, password2, phone, first_name, last_name, location]):
            messages.error(request, "All fields are required. Please fill out every field.")
            return redirect('signup')

        # Password match check
        if password != password2:
            messages.error(request, "The two passwords do not match.")
            return redirect('signup')

        # Check if email or username exists
        if MyUser.objects.filter(email=email).exists():
            messages.error(request, f"Email {email} already taken.")
            return redirect('signup')
        if MyUser.objects.filter(username=username).exists():
            messages.error(request, f"Username {username} already taken.")
            return redirect('signup')

        # Create user
        user = MyUser.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name,
            phone=phone
        )
        user.save()

        # Send welcome email
        subject = "TWENZETU ISRAEL"
        message = f"Ahsante {username} kwa kujisajili kwenye mfumo wetu kama {username}, email yako {email}. Nunua bidhaa bora na kwa bei nafuu kupitia Dimoso Electronics Center. Ahsante {username}!"
        from_email = settings.EMAIL_HOST_USER
        recipient_list = [email]
        send_mail(subject, message, from_email, recipient_list, fail_silently=True)

        # Login user
        user_login = auth.authenticate(username=username, password=password)
        auth.login(request, user_login)

        return redirect('home')

    return render(request, 'Account/signup.html')


# def signin(request):

#     if request.method == 'POST':
#         email = request.POST.get('email')
#         password = request.POST.get('password')

#         user = auth.authenticate(email=email, password=password)

#         if user is not None:
#             auth.login(request, user)
#             return redirect('home')
#         else:
#             messages.info(request, 'Credentials Invalid')
#             return redirect('signin')

#     else:
#         return render(request, 'Account/signin.html')


def signin(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        print(f"Login Username {username}")
        
        
        user = authenticate(username=username, password=password)

        if user is not None:
            login(request, user)
            

            redirect_url = request.GET.get('next', 'home')
            return redirect(redirect_url)
        else:
            messages.error(request, "Username Or Password is incorrect!!",
                           extra_tags='alert alert-warning alert-dismissible fade show')

    return render(request, 'Account/signin.html')








def signup22(request):
    if request.method == "POST":
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            
            email = request.POST.get('email')
            username = request.POST.get('username')

            
            #HIZI NI KWA AJILI KUTUMA EMAIL ENDAPO MTU AKIJISAJILI
            
            subject = "Karibu Twenzetu Israel"
            message = f"Ahsante  {username} kwa kujisajili kwenye mfumo wetu kama {username} email yako {email} "
            from_email = settings.EMAIL_HOST_USER
            recipient_list = [email]
            send_mail(subject, message, from_email, recipient_list, fail_silently=True)


            messages.success(request, f'{username} is registered successfully')
            return redirect('signin')
    else:
        form = UserRegistrationForm()

    context = {
        "form": form
    }
    return render(request, 'Account/signup.html', context)











def signin2(request):

    if request.method == 'POST':
        email = request.POST['email']
        password = request.POST['password']

        user = auth.authenticate(email=email, password=password)

        if user is not None:
            auth.login(request, user)
            return redirect('home')
        else:
            messages.info(request, 'Credentials Invalid')
            return redirect('signin')

    else:
        return render(request, 'Account/signin2.html')

@login_required(login_url='signin')
def logout(request):
    auth.logout(request)
    return redirect('signin')







#---------------------THIS IS FOR MY ACCOUNT----------------------------->

def signup_for_my_account(request):

    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')
        #role = request.POST['role']

        if password == password2:
            if MyUser.objects.filter(email=email).exists():
                messages.info(request, f"Email {email} Already Taken")
                return redirect('my_account')
            elif MyUser.objects.filter(username=username).exists():
                messages.info(request, f"Username {username} Already Taken")
                return redirect('my_account')
            else:
                user = MyUser.objects.create_user(username=username, email=email, password=password)
                user.save()


                #HIZI NI KWA AJILI KUTUMA EMAIL ENDAPO MTU AKIJISAJILI
                username = request.POST.get('email')
                #last_name = request.POST['last_name']
                email = request.POST.get('email')
                subject = "Welcome to DIMOSO ELECTRONICS CENTER"
                message = f"Ahsante  {username} kwa kujisajili kwenye mfumo wetu kama {username} email yako {email}. Nunua bidhaa bora na kwa bei nafuu kupitia Dimoso Electronics Center, unaweza kuweka order au kunitumia email kwa ajili ya kupata bidhaa zako kwa haraka. Ahsante {username} endelea kutembelea mfumo wetu "
                from_email = settings.EMAIL_HOST_USER
                recipient_list = [email]
                send_mail(subject, message, from_email, recipient_list, fail_silently=True)



                # #log user in and redirect to settings page
                user_login = auth.authenticate(email=email, password=password)
                auth.login(request, user_login)

                
                return redirect('home')
        else:
            messages.info(request, 'The Two Passwords Not Matching')
            return redirect('my_account')

    

def signin_for_my_account(request):

    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        user = auth.authenticate(email=email, password=password)

        if user is not None:
            auth.login(request, user)
            return redirect('home')
        else:
            messages.info(request, 'Credentials Invalid')
            return redirect('my_account')






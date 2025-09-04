

from django.shortcuts import render, get_object_or_404, redirect


import os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))







def AppScreen(request):

    return render(request, "MyTemplatesApp/AppScreen.html")
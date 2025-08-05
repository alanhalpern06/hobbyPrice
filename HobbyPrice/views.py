from django.shortcuts import render

def home(request):
    return render(request,'hp/home.html')
# Create your views here.

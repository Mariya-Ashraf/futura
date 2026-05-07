from django.http import HttpResponse
from django.shortcuts import render
#create your views here
def function1(request):
    return render(request,'index.html')
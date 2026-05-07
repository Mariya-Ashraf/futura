from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def function1(request):
    return render(request,'index.html')


def function2(request):
    return render(request,'first.html')

def add_form(request):
    return render(request,'form.html')
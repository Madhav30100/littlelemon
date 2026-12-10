# setting up the restaurant app
from django.shortcuts import render
from django.http import HttpResponse

def sayHello(request):
    return HttpResponse('Hello world')

# Create your views here.
def index(request):
    return render(request,'index.html',{})

# Create your views here.

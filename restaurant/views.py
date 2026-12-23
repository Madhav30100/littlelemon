# setting up the restaurant app
from django.shortcuts import render
from django.http import HttpResponse
from rest_framework import viewsets
from .models import Menu, Booking
from .serializers import MenuSerializer, BookingSerializers

def sayHello(request):
    return HttpResponse('Hello world')

# Create your views here.
def index(request):
    return render(request,'index.html',{})

# Create your views here.
class MenuViewSet(viewsets.ModelViewSet):
    queryset = Menu.objects.all()
    serializer_class = MenuSerializer
    
class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializers
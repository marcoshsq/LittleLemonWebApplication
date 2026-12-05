from django.shortcuts import render
from rest_framework import viewsets, permissions
from .models import Menu, Booking
from .serializers import MenuSerializer, BookingSerializer
def home(request):
    return render(request, 'restaurant/index.html')
class MenuViewSet(viewsets.ModelViewSet):
    queryset = Menu.objects.all().order_by('id')
    serializer_class = MenuSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all().order_by('id')
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]

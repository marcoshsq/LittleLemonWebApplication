from django.urls import path, include
from django.contrib import admin
from rest_framework.routers import DefaultRouter
from restaurant.views import MenuViewSet, BookingViewSet, home
router = DefaultRouter()
router.register('menu', MenuViewSet)
router.register('tables', BookingViewSet)
urlpatterns = [path('', home), path('admin/', admin.site.urls), path('restaurant/', home), path('restaurant/', include(router.urls)), path('restaurant/booking/', include(router.urls)), path('auth/', include('djoser.urls')), path('auth/', include('djoser.urls.authtoken'))]

from django.contrib import admin
from django.urls import path

from api.views import calculate, raschet, temperature, temperatura

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/raschet/', raschet, name='raschet'),
    path('api/temperatura/', temperatura, name='temperatura'),
    path('api/calculate/', calculate, name='calculate'),
    path('api/temperature/', temperature, name='temperature'),
]

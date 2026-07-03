from django.contrib import admin

from .models import CalculatorEntry, TemperatureEntry


@admin.register(CalculatorEntry)
class CalculatorEntryAdmin(admin.ModelAdmin):
    list_display = ('first_value', 'second_value', 'operator', 'result', 'created_at')
    search_fields = ('operator',)


@admin.register(TemperatureEntry)
class TemperatureEntryAdmin(admin.ModelAdmin):
    list_display = ('temperature', 'category', 'created_at')
    search_fields = ('category',)

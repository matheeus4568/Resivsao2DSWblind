from django.contrib import admin

from .models import Event
# Register your models here.

@admin.register(Event)
class AdminEvent(admin.ModelAdmin):
    fields = ['id', 'title', 'capacity', 'is_online', 'date', 'link']
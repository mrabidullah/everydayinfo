from django.contrib import admin
from .models import ContactMessage


# Register your models here.
admin.site.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'topic', 'subject', 'consent', 'created_at')
    list_filter = ('topic', 'consent', 'created_at')
    search_fields = ('full_name', 'email', 'subject', 'message')
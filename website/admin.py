from django.contrib import admin
from .models import Lead


@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'email', 'service_interest', 'status', 'created_at')
    list_filter = ('status', 'service_interest', 'created_at')
    search_fields = ('name', 'phone', 'email', 'message', 'notes')
    list_editable = ('status',)
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('-created_at',)

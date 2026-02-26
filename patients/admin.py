from django.contrib import admin
from .models import Patient


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'age', 'gender', 'created_by', 'created_at']
    list_filter = ['gender']
    search_fields = ['name', 'medical_history']
    readonly_fields = ['created_at', 'updated_at']

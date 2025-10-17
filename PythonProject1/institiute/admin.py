from django.contrib import admin
from .models import Institute, Board

# # Register your models here.
# admin.site.register(Institute)

@admin.register(Institute)
class InstituteAdmin(admin.ModelAdmin):
    list_display = ['name', 'total_Students']
    search_fields = ['name', 'total_Students']

@admin.register(Board)
class BoardAdmin(admin.ModelAdmin):
    list_display = ['name', 'total_Students','created_date']
    search_fields = ['name', 'total_Students','created_date']
from django.contrib import admin
from .models import CustomUser, Lab, ComputerUnit


@admin.register(CustomUser)
class CustomUserAdmin(admin.ModelAdmin):
    list_display = ('email', 'full_name', 'is_staff', 'is_active', 'date_joined')
    search_fields = ('email', 'full_name')
    list_filter = ('is_staff', 'is_superuser', 'is_active')


class ComputerUnitInline(admin.TabularInline):
    model = ComputerUnit
    extra = 1


@admin.register(Lab)
class LabAdmin(admin.ModelAdmin):
    list_display = ('lab_name', 'num_computers', 'num_monitors', 'created_by', 'created_at')
    search_fields = ('lab_name',)
    list_filter = ('created_at',)
    inlines = [ComputerUnitInline]


@admin.register(ComputerUnit)
class ComputerUnitAdmin(admin.ModelAdmin):
    list_display = ('unit_number', 'lab', 'assigned_to', 'is_working', 'created_at')
    list_filter = ('is_working', 'lab', 'created_at')
    search_fields = ('lab__lab_name', 'assigned_to')

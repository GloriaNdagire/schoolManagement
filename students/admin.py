from django.contrib import admin
from .models import Student

# Register your models here.
@admin.register(Student) 
class StudentAdmin(admin.ModelAdmin):
    list_display = ('admission_number', 'fname', 'lname', 'parent_phoneNo', 'is_active')
    list_filter = ('is_active', 'date_admitted')
    search_fields = ('admission_number', 'fname', 'lname')
    ordering = ['admission_number']

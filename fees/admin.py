from django.contrib import admin
from .models import feeStructure, feeStructure

@admin.register(feeStructure)
class feeStructureAdmin(admin.ModelAdmin):
    list_display = ('student', 'term', 'academic_year', 'tuition_fee', 'deposit', 'balance', 'is_paid')
    list_filter = ('term', 'academic_year', 'is_paid')
    search_fields = ('student__admission_number', 'student__fname', 'student__lname')
    raw_id_fields = ('student',)  
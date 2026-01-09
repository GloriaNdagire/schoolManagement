# In fees/views.py
from django.shortcuts import render
from django.http import HttpResponse
from students.models import Student
from fees.models import feeStructure


def home(request):
    """Homepage with summary statistics"""
    total_students = Student.objects.count()
    active_students = Student.objects.filter(is_active=True).count()
    total_fees_due = feeStructure.objects.filter(is_paid=False).aggregate(models.Sum('total_fee'))
    #recent_payments = Payment.objects.order_by('-payment_date')[:5]
    
    context = {
        'total_students': total_students,
        'active_students': active_students,
        'total_fees_due': total_fees_due['total_fee__sum'] or 0,
        #'recent_payments': recent_payments,
    }
    return render(request, 'fees/home.html', context)
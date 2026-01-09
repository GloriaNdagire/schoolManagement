# In fees/models.py
from django.db import models
from students.models import Student

class feeStructure(models.Model):

    TERM_CHOICES = [
        ('Term 1', 'Term 1'),
        ('Term 2', 'Term 2'),
        ('Term 3', 'Term 3'),
    ]
    
    # Academic Year (e.g., 2024-2025)
    ACADEMIC_YEAR_CHOICES = [
        ('2024-2025', '2024-2025'),
        ('2025-2026', '2025-2026'),
        ('2026-2027', '2026-2027'),
    ]
    
    # Relationships
    student = models.ForeignKey(
        Student, 
        on_delete=models.CASCADE,
        related_name='fee_structures',
        help_text="Select the student"
    )
    
    # Term Information
    term = models.CharField(
        max_length=10, 
        choices=TERM_CHOICES
    )
    academic_year = models.CharField(
        max_length=9, 
        choices=ACADEMIC_YEAR_CHOICES
    )
    
    # Fees Breakdown
    tuition_fee = models.DecimalField(
        max_digits=10, 
        decimal_places=2,
        default=0.00,
        help_text="Main tuition fee"
    )
    deposit = models.DecimalField(
        max_digits=10, 
        decimal_places=2,
        default=0.00,
        help_text="Initial deposit/registration fee"
    )
    amount_paid = models.DecimalField(
        max_digits=10, 
        decimal_places=2,
        default=0.00,
        help_text="Total amount paid so far"
    )
    balance = models.DecimalField(
        max_digits=10, 
        decimal_places=2,
        default=0.00,
        help_text="Remaining balance (auto-calculated)"
    )
    total_fee = models.DecimalField(
        max_digits=10, 
        decimal_places=2,
        default=0.00,
        help_text="Total fee for the term"
    )
    
    # Status
    is_paid = models.BooleanField(default=False)
    due_date = models.DateField()
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def save(self, *args, **kwargs):
        """
        Automatically calculate:
        1. total_fee = tuition_fee + deposit
        2. balance = total_fee - amount_paid
        3. Update is_paid status
        """
        # Calculate total fee
        self.total_fee = self.tuition_fee + self.deposit
        
        # Calculate balance
        self.balance = self.total_fee - self.amount_paid
        
        # Update payment status
        self.is_paid = self.balance <= 0
        
        super().save(*args, **kwargs)
    
    def make_payment(self, amount):
        """Method to add a payment"""
        self.amount_paid += amount
        self.save()  # This triggers save() which recalculates balance
    
    def __str__(self):
        return f"{self.student.admission_number} - {self.term} {self.academic_year}"
    
    @property
    def payment_status(self):
        """Returns payment status with color coding"""
        if self.is_paid:
            return "Paid"
        elif self.balance > 0:
            return f"Balance: {self.balance}"
        else:
            return "Fully Paid"
    
    class Meta:
        ordering = ['-academic_year', 'term', 'student__admission_number']
        unique_together = ['student', 'term', 'academic_year']  # Prevent duplicates
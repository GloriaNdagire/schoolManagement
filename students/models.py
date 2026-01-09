# In students/models.py
from django.db import models
import uuid

class Student(models.Model):
 
    # Auto-generated unique ID (better than sequential IDs)
    student_id = models.UUIDField(
        primary_key=True, 
        default=uuid.uuid4, 
        editable=False,
        unique=True
    )
    
    # Basic Info
    admission_number = models.CharField(
        max_length=20, 
        unique=True,
        help_text="Unique school admission number"
    )
    fname = models.CharField(max_length=50)
    lname = models.CharField(max_length=50)
    date_of_birth = models.DateField()
    
    # Parent Information
    parent_name = models.CharField(max_length=50)
    parent_phoneNo = models.CharField(
        max_length=15,
        help_text="Format: 07XXXXXXXX"
    )
    
    # Guardian Information (if different from parent)
    guardian_name = models.CharField(
        max_length=50, 
        blank=True,
        help_text="Leave blank if same as parent"
    )

    guardian_phoneNo = models.CharField(
        max_length=15, 
        blank=True,
        help_text="Format: 07XXXXXXXX"
    )
    
    # School Info
    date_admitted = models.DateField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    # Methods
    def __str__(self):
        return f"{self.admission_number} - {self.first_name} {self.last_name}"
    
    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"
    
    @property
    def parent_full_name(self):
        return f"{self.parent_first_name} {self.parent_last_name}"
    
    @property
    def guardian_full_name(self):
        if self.guardian_first_name:
            return f"{self.guardian_first_name} {self.guardian_last_name}"
        return self.parent_full_name
    
    class Meta:
        ordering = ['admission_number']
        verbose_name = "Student"
        verbose_name_plural = "Students"
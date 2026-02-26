"""
Doctors App - Doctor Model
Stores doctor information.
"""

from django.db import models


class Doctor(models.Model):
    """
    Doctor record - available for assignment to patients.
    """
    name = models.CharField(max_length=255)
    specialization = models.CharField(max_length=255)
    experience_years = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'doctors_doctor'
        ordering = ['name']
        verbose_name = 'Doctor'
        verbose_name_plural = 'Doctors'

    def __str__(self):
        return f'Dr. {self.name} ({self.specialization})'

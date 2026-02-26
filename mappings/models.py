"""
Mappings App - Patient-Doctor Assignment Model
Links patients to doctors with assignment timestamp.
"""

from django.db import models
from patients.models import Patient
from doctors.models import Doctor


class PatientDoctorMapping(models.Model):
    """
    Assignment of a doctor to a patient.
    Prevents duplicate assignments (unique together on patient, doctor).
    """
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='doctor_mappings')
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='patient_mappings')
    assigned_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'mappings_patientdoctormapping'
        ordering = ['-assigned_at']
        unique_together = [['patient', 'doctor']]
        verbose_name = 'Patient-Doctor Mapping'
        verbose_name_plural = 'Patient-Doctor Mappings'

    def __str__(self):
        return f'{self.patient.name} -> Dr. {self.doctor.name}'

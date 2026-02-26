"""
Mappings App - Patient-Doctor Assignment API Views
"""

from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import PatientDoctorMapping
from .serializers import PatientDoctorMappingSerializer
from .permissions import IsPatientOwnerForMapping
from patients.models import Patient


class MappingListCreateView(generics.ListCreateAPIView):
    """
    GET  /api/mappings/     - List mappings (only for current user's patients)
    POST /api/mappings/     - Assign doctor to patient
    """
    serializer_class = PatientDoctorMappingSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        # Only show mappings where the patient was created by current user
        return PatientDoctorMapping.objects.filter(patient__created_by=self.request.user)

    def perform_create(self, serializer):
        # Validate that patient belongs to user
        patient_id = self.request.data.get('patient')
        patient = Patient.objects.filter(pk=patient_id, created_by=self.request.user).first()
        if not patient:
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied('You can only assign doctors to your own patients.')
        serializer.save()


class MappingListByPatientView(generics.ListAPIView):
    """
    GET /api/mappings/patient/<patient_id>/  - List mappings for a specific patient
    """
    serializer_class = PatientDoctorMappingSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        patient_id = self.kwargs['patient_id']
        return PatientDoctorMapping.objects.filter(
            patient_id=patient_id,
            patient__created_by=self.request.user,
        )


class MappingDetailView(generics.DestroyAPIView):
    """
    DELETE /api/mappings/<id>/  - Remove doctor assignment from patient
    """
    permission_classes = [IsAuthenticated, IsPatientOwnerForMapping]

    def get_queryset(self):
        return PatientDoctorMapping.objects.filter(patient__created_by=self.request.user)

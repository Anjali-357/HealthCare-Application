"""
Patients App - CRUD API Views
All endpoints require authentication. Users see only their own patients.
"""

from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import Patient
from .serializers import PatientSerializer
from .permissions import IsPatientOwner


class PatientListCreateView(generics.ListCreateAPIView):
    """
    GET  /api/patients/     - List patients created by logged-in user
    POST /api/patients/     - Create new patient (created_by = current user)
    """
    serializer_class = PatientSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Patient.objects.filter(created_by=self.request.user)

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)


class PatientDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET    /api/patients/<id>/  - Retrieve patient
    PUT    /api/patients/<id>/  - Update patient
    DELETE /api/patients/<id>/  - Delete patient
    """
    serializer_class = PatientSerializer
    permission_classes = [IsAuthenticated, IsPatientOwner]

    def get_queryset(self):
        return Patient.objects.filter(created_by=self.request.user)

"""
Doctors App - CRUD API Views
All endpoints require authentication.
"""

from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import Doctor
from .serializers import DoctorSerializer


class DoctorListCreateView(generics.ListCreateAPIView):
    """
    GET  /api/doctors/     - List all doctors
    POST /api/doctors/     - Create new doctor
    """
    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer
    permission_classes = [IsAuthenticated]


class DoctorDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET    /api/doctors/<id>/  - Retrieve doctor
    PUT    /api/doctors/<id>/  - Update doctor
    DELETE /api/doctors/<id>/  - Delete doctor
    """
    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer
    permission_classes = [IsAuthenticated]

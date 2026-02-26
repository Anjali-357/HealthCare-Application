"""
Doctors App - Serializers
"""

from rest_framework import serializers
from .models import Doctor


class DoctorSerializer(serializers.ModelSerializer):
    """Serializer for Doctor CRUD operations."""

    class Meta:
        model = Doctor
        fields = ['id', 'name', 'specialization', 'experience_years', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

    def validate_experience_years(self, value):
        """Ensure experience is 0-60 years."""
        if value < 0 or value > 60:
            raise serializers.ValidationError('Experience years must be between 0 and 60.')
        return value

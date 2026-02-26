"""
Patients App - Serializers
Validation and serialization for Patient model.
"""

from rest_framework import serializers
from .models import Patient


class PatientSerializer(serializers.ModelSerializer):
    """Serializer for Patient CRUD operations."""

    class Meta:
        model = Patient
        fields = ['id', 'name', 'age', 'gender', 'medical_history', 'created_by', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_by', 'created_at', 'updated_at']

    def validate_age(self, value):
        """Ensure age is reasonable (1-150)."""
        if value < 1 or value > 150:
            raise serializers.ValidationError('Age must be between 1 and 150.')
        return value

    def validate_gender(self, value):
        """Ensure gender is one of M, F, O."""
        valid = ['M', 'F', 'O']
        if value.upper() not in valid:
            raise serializers.ValidationError(f'Gender must be one of: {", ".join(valid)}')
        return value.upper()

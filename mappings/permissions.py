"""
Mappings App - Permissions
Users can only manage mappings for patients they created.
"""

from rest_framework import permissions


class IsPatientOwnerForMapping(permissions.BasePermission):
    """Allow access only if the mapping's patient was created by the user."""

    def has_object_permission(self, request, view, obj):
        return obj.patient.created_by == request.user

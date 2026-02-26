"""
Patients App - Custom Permissions
Ensures users can only access their own patients.
"""

from rest_framework import permissions


class IsPatientOwner(permissions.BasePermission):
    """Allow access only to patients created by the logged-in user."""

    def has_object_permission(self, request, view, obj):
        return obj.created_by == request.user

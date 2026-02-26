"""
Doctors App - Permissions
Uses default IsAuthenticated for all doctor endpoints.
"""

from rest_framework import permissions

# Doctors are accessible to any authenticated user - no custom permission needed.
# IsAuthenticated is applied at view level.

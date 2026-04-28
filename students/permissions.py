from rest_framework.permissions import BasePermission

class IsAdminOrFaculty(BasePermission):
    def has_permission(self, request, view):
        return request.user.groups.filter(name__in=['Admin', 'Faculty']).exists()


class IsOwnerStudent(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.owner == request.user
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from .models import StudentRecord
from .serializers import StudentRecordSerializer
from .permissions import IsAdminOrFaculty, IsOwnerStudent


class StudentRecordViewSet(ModelViewSet):
    queryset = StudentRecord.objects.all()
    serializer_class = StudentRecordSerializer

    def get_permissions(self):
        if self.action in ['create', 'destroy']:
            permission_classes = [IsAdminUser]

        elif self.action in ['update', 'partial_update']:
            permission_classes = [IsAdminOrFaculty]

        elif self.action in ['retrieve']:
            permission_classes = [IsAuthenticated, IsOwnerStudent]

        else:
            permission_classes = [IsAuthenticated]

        return [permission() for permission in permission_classes]

    def get_queryset(self):
        user = self.request.user

        # Student → only see their own record
        if user.groups.filter(name='Student').exists():
            return StudentRecord.objects.filter(owner=user)

        # Admin & Faculty → see all
        return StudentRecord.objects.all()
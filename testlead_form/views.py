from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets, permissions
from testlead_form.models import StudentForm
from testlead_form.serializers import StudentFormSerializer

class StudentFormViewSet(viewsets.ModelViewSet):
    serializer_class = StudentFormSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return StudentForm.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

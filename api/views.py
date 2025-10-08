from .models import StudentModel
from .stud_serialization import StudentSerializers
from rest_framework.viewsets import ModelViewSet

class CRUD(ModelViewSet):
    queryset=StudentModel.objects.all()
    serializer_class=StudentSerializers
    
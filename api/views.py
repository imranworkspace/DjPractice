from .models import StudentModel
from .stud_serialization import StudentSerializers
from rest_framework.viewsets import ModelViewSet
from rest_framework.throttling import AnonRateThrottle,UserRateThrottle
from rest_framework.filters import OrderingFilter,SearchFilter
from api.custom_pagination import MyCustomPageNumberPagination,MyCustomLimitoffset
from rest_framework.authentication import BasicAuthentication
from rest_framework.permissions import IsAdminUser


class CRUD(ModelViewSet):
    queryset=StudentModel.objects.all()
    serializer_class=StudentSerializers
    throttle_classes=[UserRateThrottle,AnonRateThrottle]
    filter_backends = [OrderingFilter,SearchFilter]
    ordering_fields=['std_name']
    search_fields=['std_name']
    pagination_class = MyCustomLimitoffset
    authentication_classes=[BasicAuthentication]
    permission_classes = [IsAdminUser]
    



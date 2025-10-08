from rest_framework.response import Response
from rest_framework import status
from .models import StudentModel
from .stud_serialization import StudentSerializers
from rest_framework.decorators import api_view
from django.views.decorators.csrf import csrf_exempt


@api_view(['GET','POST','PUT','PATCH','DELETE'])
@csrf_exempt
def fbv_crud(request,pk=None):
    if request.method=='GET':
        if pk is not None:
            try:
                std_=StudentModel.objects.get(pk=pk)
                seri = StudentSerializers(std_)
                return Response({'res':seri.data},status=status.HTTP_200_OK)
            except StudentModel.DoesNotExist:
                return Response({'res':f'{pk} id not found'},status=status.HTTP_404_NOT_FOUND)
        else:
            all=StudentModel.objects.all()
            seri = StudentSerializers(all,many=True)
            return Response({'res':seri.data},status=status.HTTP_200_OK)
    if request.method=='POST':
        seri = StudentSerializers(data=request.data)
        if seri.is_valid():
            sroll=seri.validated_data['roll']
            sname=seri.validated_data['std_name']
            semail=seri.validated_data['std_email']
            stud_create = StudentModel.objects.create(roll=sroll,std_name=sname,std_email=semail)
            stud_create.save()
            return Response({'res':f'record created with {sname} name '},status=status.HTTP_200_OK)
        else:
            return Response({'res':seri.errors},status=status.HTTP_400_BAD_REQUEST)
    if request.method=='PUT':
        try:
            std_put=StudentModel.objects.get(pk=pk)
            seri = StudentSerializers(std_put,data=request.data,partial=False)
            if seri.is_valid():
                seri.save()
                return Response({'res':'user fully updated'},status=status.HTTP_200_OK)
        except StudentModel.DoesNotExist:
            return Response({'res':f'{std_put} id not found'},status=status.HTTP_404_NOT_FOUND)

    if request.method=='PATCH':
            try:
                std_patch=StudentModel.objects.get(pk=pk)
                seri = StudentSerializers(std_patch,data=request.data,partial=True)
                if seri.is_valid():
                    seri.save()
                return Response({'res':'user partial updated'},status=status.HTTP_200_OK)
            except StudentModel.DoesNotExist:
                return Response({'res':f'{std_patch} id not found'},status=status.HTTP_404_NOT_FOUND)
    if request.method=='DELETE':
            try:
                std_delete=StudentModel.objects.get(pk=pk)
                std_delete.delete()
                return Response({'res':'user deleted'},status=status.HTTP_200_OK)
            except StudentModel.DoesNotExist:
                return Response({'res':f'{std_delete} not found'},status=status.HTTP_404_NOT_FOUND)

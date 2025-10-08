from rest_framework import serializers
from .models import StudentModel
from rest_framework import validators
from rest_framework.validators import UniqueValidator

class StudentSerializers(serializers.ModelSerializer):
    class Meta:
        model = StudentModel
        fields='__all__'

    def email_match(value):
        if '@gmail.com' not in value:
            raise serializers.ValidationError('please enter valid email with "xyz@gmail.com" ')

    roll=serializers.IntegerField()
    std_name=serializers.CharField(max_length=25)
    std_email=serializers.EmailField(validators=[email_match, UniqueValidator(queryset=StudentModel.objects.all())])

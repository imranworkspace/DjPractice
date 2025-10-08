from rest_framework import serializers
from .models import StudentModel
from rest_framework import validators
from rest_framework.validators import UniqueValidator

class StudentSerializers(serializers.ModelSerializer):
	class Meta:
		model = StudentModel
		fields='__all__'
	'''1.custom validation'''
	def email_match(value):
		if '@gmail.com' not in value:
			raise serializers.ValidationError('please enter valid email with "xyz@gmail.com" ')

	roll=serializers.IntegerField()
	std_name=serializers.CharField(max_length=25)
	std_email=serializers.EmailField(validators=[email_match, UniqueValidator(queryset=StudentModel.objects.all())])

	'''2.field level validation'''
	def validate_roll(self,value):
		if value==5:
			raise serializers.ValidationError('seat full')
		return value
	
	'''3.custom validation'''
	def validate(self, data):
		nm=data.get('std_name')
		em=data.get('std_email')
		if nm=='imran' and em=='imran@gmail.com':
			raise serializers.ValidationError('cannot user username and password')
		return data
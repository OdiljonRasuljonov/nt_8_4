from rest_framework import serializers
from .models import Course

class CourseSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField(max_length=255)

class StudentSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    first_name = serializers.CharField(max_length=50)
    last_name = serializers.CharField(max_length=50)
    email = serializers.EmailField()
    phone = serializers.CharField(max_length=9)
    age = serializers.IntegerField()
    course = serializers.PrimaryKeyRelatedField(queryset=Course.objects.all())
    created_at = serializers.DateTimeField(read_only=True)
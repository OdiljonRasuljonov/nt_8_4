from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.request import Request

from .models import Course, Student
from .serializers import CourseSerializer, StudentSerializer

class CourseAPIView(APIView):
    def get(self, request: Request, pk: int = None):
        if not pk:
            courses = Course.objects.all()
            return Response(CourseSerializer(courses, many=True).data)
        else:
            course = get_object_or_404(Course, pk=pk)
            return Response(CourseSerializer(course).data)

    def post(self, request: Request, pk: int = None):
        if pk:
            return Response({"message": "Method POST Not Allowed"}, status=status.HTTP_405_METHOD_NOT_ALLOWED)
        serializer = CourseSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        course = Course.objects.create(**serializer.validated_data)
        return Response(CourseSerializer(course).data)

    def put(self, request: Request, pk: int = None):
        if pk:
            course = get_object_or_404(Course, pk=pk)
            serializer = CourseSerializer(data=request.data)
            serializer.is_valid(raise_exception=True)

            course.name = serializer.validated_data.get('name', course.name)

            course.save()
            return Response(CourseSerializer(course).data)
        else:
            return Response({"message": "Method PUT Not Allowed"}, status=status.HTTP_405_METHOD_NOT_ALLOWED)

    def delete(self, request: Request, pk: int = None):
        if not pk:
            return Response({"message": "Method Delete Not Allowed"}, status=status.HTTP_405_METHOD_NOT_ALLOWED)
        else:
            course = get_object_or_404(Course, pk=pk)
            course.delete()
            return Response({"message": "Course Deleted Successful"}, status=status.HTTP_204_NO_CONTENT)



class StudentAPIView(APIView):
    def get(self, request: Request, pk: int = None):
        if not pk:
            students = Student.objects.all()
            return Response(StudentSerializer(students, many=True).data)
        else:
            student = get_object_or_404(Student, pk=pk)
            return Response(StudentSerializer(student).data)

    def post(self, request: Request, pk: int = None):
        if pk:
            return Response({"message": "Method POST Not Allowed"}, status=status.HTTP_405_METHOD_NOT_ALLOWED)
        serializer = StudentSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        student = Student.objects.create(**serializer.validated_data)
        return Response(StudentSerializer(student).data, status=status.HTTP_201_CREATED)

    def put(self, request: Request, pk: int = None):
        if not pk:
            return Response({"message": "Method PUT Not Allowed"}, status=status.HTTP_405_METHOD_NOT_ALLOWED)
        student = get_object_or_404(Student, pk=pk)
        serializer = StudentSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        student.first_name = serializer.validated_data.get('first_name', student.first_name)
        student.last_name = serializer.validated_data.get('last_name', student.last_name)
        student.email = serializer.validated_data.get('email', student.email)
        student.phone = serializer.validated_data.get('phone', student.phone)
        student.age = serializer.validated_data.get('age', student.age)
        student.course = serializer.validated_data.get('course', student.course)
        student.save()
        return Response(StudentSerializer(student).data)

    def delete(self, request: Request, pk: int = None):
        if not pk:
            return Response({"message": "Method DELETE Not Allowed"}, status=status.HTTP_405_METHOD_NOT_ALLOWED)
        student = get_object_or_404(Student, pk=pk)
        student.delete()
        return Response({"message": "Student Deleted Successful"}, status=status.HTTP_204_NO_CONTENT)
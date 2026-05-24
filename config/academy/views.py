from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.request import Request
from django.forms.models import model_to_dict

from .models import Course, Student

class CourseAPIView(APIView):
    def get(self, request: Request, pk: int = None):
        if not pk:
            courses = Course.objects.all()
            course_list = []
            for course in courses:
                course_list.append(
                    {
                        'id': course.id,
                        'name': course.name,
                    }
                )
            return Response(course_list)
        else:
            course = Course.objects.get(pk=pk)
            return Response(model_to_dict(course))


class StudentAPIView(APIView):
    def get(self, request: Request, pk: int = None):
        if not pk:
            students = Student.objects.all()
            student_list = []
            for student in students:
                student_list.append(
                    {
                        'id': student.id,
                        'first_name': student.first_name,
                        'last_name': student.last_name,
                        'email': student.email,
                        'phone': student.phone,
                        'age': student.age,
                        'course': student.course.name,
                        'created_at': student.created_at,
                    }
                )
            return Response(student_list)
        else:
            student = Student.objects.get(pk=pk)
            return Response(model_to_dict(student))
from rest_framework import status
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404
from .serializers import CourseSerializer, StudentSerializer

from .models import Courses, Students



# -----------------------course-------------------
class CoursesAPIView(APIView):
    def get(self, request: Request, pk: int = None):
        if not pk:
            courses = Courses.objects.all()
            return  Response(CourseSerializer(courses, many=True).data)
        else:
            course = Courses.objects.get(pk=pk)
            return Response(CourseSerializer(course).data)


    def post(self, requeat: Request):
        serializer = CourseSerializer(data=requeat.data)
        serializer.is_valid(raise_exception=True)
        course = Courses.objects.create(**serializer.validated_data)
        return Response(CourseSerializer(course).data)

    def put(request: Request, pk: int = None):
        if pk:
            course = get_object_or_404(Courses, pk=pk)
            serializer = CourseSerializer(data=request.data)
            serializer.is_valid(raise_exception=True)

            course.name = serializer.validated_data.get('name'), course.name

            course.save()
            return Response(CourseSerializer(course).data)
        else:
            return  Response({"message": "Metod PUT not allowed"}, status=status.HTTP_405_METHOD_NOT_ALLOWED)

    def delete(request: Request, pk:int =  None):
        if not pk:
            return  Response({"message": "Metod PUT not allowed"}, status=status.HTTP_405_METHOD_NOT_ALLOWED)
        else:
            course = get_object_or_404(Courses, pk=pk)
            course.delete()
            return Response({"message": "Courses deleted succesful"}, status=status.HTTP_204_NO_CONTENT)




class Student (APIView):
    def get(self, request: Request, pk: int = None):
        if not pk:
            students = Students.objects.all()
            return  Response(StudentSerializer(students, many=True).data)
        else:
            student = Students.objects.get(pk=pk)
            return Response(StudentSerializer(student).data)


    def post(self, requeat: Request):
        serializer = StudentSerializer(data=requeat.data)
        serializer.is_valid(raise_exception=True)
        student = Students.objects.create(**serializer.validated_data)
        return Response(StudentSerializer(student).data)

    def put(request: Request, pk: int = None):
        if pk:
            student = get_object_or_404(Students, pk=pk)
            serializer = StudentSerializer(data=request.data)
            serializer.is_valid(raise_exception=True)

            student.name = serializer.validated_data.get('name'), student.name

            student.save()
            return Response(StudentSerializer(student).data)
        else:
            return  Response({"message": "Metod PUT not allowed"}, status=status.HTTP_405_METHOD_NOT_ALLOWED)

    def delete(request: Request, pk:int =  None):
        if not pk:
            return  Response({"message": "Metod PUT not allowed"}, status=status.HTTP_405_METHOD_NOT_ALLOWED)
        else:
            student = get_object_or_404(Students, pk=pk)
            student.delete()
            return Response({"message": "Students deleted succesful"}, status=status.HTTP_204_NO_CONTENT)




from rest_framework import status
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView
from unicodedata import category

from .serializers import CourseSerializer, StudentSerializer

from .models import Courses, Students



# -----------------------course-------------------
# class CoursesAPIView(APIView):
#     def get(self, request: Request, pk: int = None):
#         if not pk:
#             courses = Courses.objects.all()
#             return  Response(CourseSerializer(courses, many=True).data)
#         else:
#             course = Courses.objects.get(pk=pk)
#             return Response(CourseSerializer(course).data)
#
#
#     def post(self, requeat: Request):
#         serializer = CourseSerializer(data=requeat.data)
#         serializer.is_valid(raise_exception=True)
#         course = Courses.objects.create(**serializer.validated_data)
#         return Response(CourseSerializer(course).data)
#
#     def put(request: Request, pk: int = None):
#         if pk:
#             course = get_object_or_404(Courses, pk=pk)
#             serializer = CourseSerializer(data=request.data)
#             serializer.is_valid(raise_exception=True)
#
#             course.name = serializer.validated_data.get('name'), course.name
#
#             course.save()
#             return Response(CourseSerializer(course).data)
#         else:
#             return  Response({"message": "Metod PUT not allowed"}, status=status.HTTP_405_METHOD_NOT_ALLOWED)
#
#     def delete(request: Request, pk:int =  None):
#         if not pk:
#             return  Response({"message": "Metod PUT not allowed"}, status=status.HTTP_405_METHOD_NOT_ALLOWED)
#         else:
#             course = get_object_or_404(Courses, pk=pk)
#             course.delete()
#             return Response({"message": "Courses deleted succesful"}, status=status.HTTP_204_NO_CONTENT)
#
#
#
#
# class Student (APIView):
#     def get(self, request: Request, pk: int = None):
#         if not pk:
#             students = Students.objects.all()
#             return  Response(StudentSerializer(students, many=True).data)
#         else:
#             student = Students.objects.get(pk=pk)
#             return Response(StudentSerializer(student).data)
#
#
#     def post(self, requeat: Request):
#         serializer = StudentSerializer(data=requeat.data)
#         serializer.is_valid(raise_exception=True)
#         student = Students.objects.create(**serializer.validated_data)
#         return Response(StudentSerializer(student).data)
#
#     def put(request: Request, pk: int = None):
#         if pk:
#             student = get_object_or_404(Students, pk=pk)
#             serializer = StudentSerializer(data=request.data)
#             serializer.is_valid(raise_exception=True)
#
#             student.name = serializer.validated_data.get('name'), student.name
#
#             student.save()
#             return Response(StudentSerializer(student).data)
#         else:
#             return  Response({"message": "Metod PUT not allowed"}, status=status.HTTP_405_METHOD_NOT_ALLOWED)
#
#     def delete(request: Request, pk:int =  None):
#         if not pk:
#             return  Response({"message": "Metod PUT not allowed"}, status=status.HTTP_405_METHOD_NOT_ALLOWED)
#         else:
#             student = get_object_or_404(Students, pk=pk)
#             student.delete()
#             return Response({"message": "Students deleted succesful"}, status=status.HTTP_204_NO_CONTENT)

# courses
class CoursesAPIView(ListCreateAPIView):
    queryset = Courses.objects.all()
    serializer_class = CourseSerializer

    def get_queryset(self):
        course_id = self.kwargs.get('course_id')
        if course_id:
            return self.queryset.filter(course_id=course_id)
        return self.queryset.all()

    def get_serializer_class(self):
        if self.request.user.is_staff:
            return CourseSerializer
        return CourseSerializer




class CoursesRetrieveAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Courses.objects.all()
    serializer_class = CourseSerializer
    lookup_field = 'pk'
    lookup_url_kwarg = 'course_id'


# students
class StudentAPIView(ListCreateAPIView):
    queryset = Students.objects.all()
    serializer_class = StudentSerializer

    def get_queryset(self):
        student_id = self.kwargs.get('student_id')
        if student_id:
            return self.queryset.filter(student_id=student_id)
        return self.queryset.all()

    def get_serializer_class(self):
        if self.request.user.is_staff:
            return StudentSerializer
        return StudentSerializer

class StudentRetrieveAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Students.objects.all()
    serializer_class = StudentSerializer
    lookup_field = 'pk'
    lookup_url_kwarg = 'student_id'

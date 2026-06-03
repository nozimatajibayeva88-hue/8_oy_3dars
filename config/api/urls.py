from django.urls import path
from .views import StudentAPIView, StudentRetrieveAPIView, CoursesRetrieveAPIView, CoursesAPIView

urlpatterns = [
    path('courses/', CoursesAPIView.as_view()),
    path('courses/<int:pk>/', CoursesRetrieveAPIView.as_view()),

    path('students/', StudentAPIView.as_view()),
    path('students/<int:pk>/', StudentRetrieveAPIView.as_view())
]


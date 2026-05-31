from .views import CoursesAPIView
from django.urls import path

urlpatterns = [
    path('courses/', CoursesAPIView.as_view()),
    path('courses/<int:pk>/', CoursesAPIView.as_view()),

]
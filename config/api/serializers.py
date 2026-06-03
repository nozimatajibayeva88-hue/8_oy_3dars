from rest_framework import serializers
from  .models import Courses, Students

class CourseSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField(max_length=255, required=True)


class StudentSerializer(serializers.ModelSerializer):
    course_write = serializers.ChoiceField(
        choices= Courses.objects.all(),
        write_only = True
    )

    class Meta:
        model = Students
        fields = ['full_name', 'address', 'age', 'course', 'course_write']
        depth = 1

        def create(self, validate_data):
            course_write = validate_data.pop('category_write')
            student = Students.objects.create(course=course_write, **validate_data)
            student.save()
            return  Students

        def update(self, instance, validate_data):
            instance.category = validate_data.pop('category_write') or instance.course
            for attr, value in validate_data.items():
                setattr(instance, attr, value)
            instance.save()
            return instance

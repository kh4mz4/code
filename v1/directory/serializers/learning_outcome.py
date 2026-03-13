from rest_framework import serializers

from courses.models import LearningOutcome, Course
from v1.students.services.exceptions import CourseDoesNotExistException


class LearningOutcomeCreateSerializer(serializers.ModelSerializer):
    course = serializers.UUIDField(write_only=True)

    class Meta:
        model = LearningOutcome
        fields = "__all__"

    def validate(self, attrs):
        course_uuid = attrs.get("course")
        try:
            course = Course.objects.get(unique_uuid=course_uuid)
        except Course.DoesNotExist:
            raise CourseDoesNotExistException()
        else:
            attrs['course'] = course
        return attrs


class LearningOutcomeUpdateSerializer(serializers.ModelSerializer):

    class Meta:
        model = LearningOutcome
        fields = [
            "id",
            "description",
            "index"
        ]

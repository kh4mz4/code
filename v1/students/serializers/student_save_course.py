from rest_framework import serializers

from courses.models import Course, CourseCategory
from directory.models import Category
from students.models import StudentSaveCourse
from v1.directory.serializers.category import CategoryDataSerializer
from v1.students.services.exceptions import CourseDoesNotExistException
from v1.teachers.serializers.teacher import TeacherDateSerializer


class StudentSaveCourseSerializer(serializers.Serializer):
    course = serializers.UUIDField()
    is_save = serializers.BooleanField()

    def validate(self, attrs):
        course_uuid = attrs.get("course")
        try:
            course = Course.objects.get(unique_uuid=course_uuid)
        except Course.DoesNotExist:
            raise CourseDoesNotExistException()
        else:
            attrs['course'] = course
            return attrs


class StudentSaveCourseGetSerializer(serializers.ModelSerializer):
    teacher = serializers.SerializerMethodField()
    categories = serializers.SerializerMethodField()
    price = serializers.SerializerMethodField()
    is_save = serializers.SerializerMethodField()

    class Meta:
        model = Course
        fields = [
            "unique_uuid",
            "title",
            "description",
            "teaser",
            "teacher",
            "discount_percent",
            "language",
            "categories",
            "cover",

            "price",
            "stars",
            "is_save",
        ]

    def get_teacher(self, obj):
        if obj.teacher:
            return TeacherDateSerializer(obj.teacher, many=False, context=self.context).data
        else:
            return None

    def get_categories(self, obj):
        if course_category := CourseCategory.objects.filter(course_id=obj.id):
            try:
                return CategoryDataSerializer(
                    Category.objects.filter(id__in=course_category.values_list("category_id", flat=True)),
                    many=True, context=self.context).data
            except Exception as e:
                print(e)
                return None
        else:
            return None

    def get_price(self, obj):
        return f"{obj.price_usd} $"

    def get_is_save(self, obj):
        try:

            if request := self.context.get("request"):

                if student := request.user:
                    try:
                        StudentSaveCourse.objects.get(course_id=obj.id, student=student)
                    except StudentSaveCourse.DoesNotExist:
                        return False
                    else:
                        return True
                else:
                    return False
            else:
                return False
        except Exception as e:
            print(e)
            return False

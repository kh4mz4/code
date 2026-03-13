from django.db.models import Sum
from rest_framework import serializers

from directory.models import Category
from staffs.models import Staff
from courses.models import Course, Comment, Lesson
from students.models import StudentSaveCourse


class TeacherInfoSerializer(serializers.ModelSerializer):
    full_name = serializers.CharField(source="get_full_name")
    job_type = serializers.SerializerMethodField()
    stars = serializers.SerializerMethodField()
    comments = serializers.SerializerMethodField()
    students = serializers.SerializerMethodField()
    lessons = serializers.SerializerMethodField()

    class Meta:
        model = Staff
        fields = [
            "avatar",
            "description",
            "full_name",
            "job_type",
            "stars",
            "comments",
            "students",
            "lessons",
        ]

    def get_lessons(self, obj):
        try:
            return Lesson.objects.filter(course__teacher_id=obj.id).count()
        except Exception as e:
            print(e)
            return 0

    def get_students(self, obj):
        return 0

    def get_comments(self, obj):
        try:
            return Comment.objects.filter(course__teacher_id=obj.id).count()
        except Exception as e:
            print(e)
            return 0

    def get_stars(self, obj):
        try:
            return Course.objects.filter(teacher__uuid=obj.uuid).aggregate(Sum("stars")).get("stars_sum")
        except Exception as e:
            print(e)
            return 0

    def get_job_type(self, obj):
        try:
            return obj.job_type.name
        except Exception as e:
            print(e)
            return None


class TeacherCourseSerializer(serializers.ModelSerializer):
    class CategorySerializer(serializers.ModelSerializer):
        class Meta:
            model = Category
            fields = [
                "name"
            ]

    category = serializers.SerializerMethodField()
    is_save = serializers.SerializerMethodField()
    price = serializers.SerializerMethodField()

    class Meta:
        model = Course
        fields = [
            "unique_uuid",
            "cover",
            "category",
            "title",
            "language",
            "is_save",
            "price",
        ]

    def get_category(self, obj):
        try:
            categories = Category.objects.filter(coursecategory__course_id=obj.id)
            return self.CategorySerializer(categories, many=True, context=self.context).data
        except Exception as e:
            print(e)
            return None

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
        except:
            return False

    def get_price(self, obj):
        return f"{obj.price_usd} $"

from rest_framework import serializers

from apps.staffs.models import Staff
from apps.courses.models import Course, Lesson
from apps.students.models import StudentSaveCourse
from courses.models import LearningOutcome, Comment, CourseCategory
from directory.models import Category
from students.models import Students


class CourseDetailSerializer(serializers.ModelSerializer):
    class TeacherDataSerializer(serializers.ModelSerializer):
        full_name = serializers.CharField(source="get_full_name")
        job_type = serializers.CharField(source="get_job_type")

        class Meta:
            model = Staff
            fields = [
                "avatar",
                "full_name",
                "job_type",
            ]

    teacher = TeacherDataSerializer()
    lesson_and_doc_count = serializers.SerializerMethodField()
    is_save = serializers.SerializerMethodField()

    class Meta:
        model = Course
        fields = [
            "title",
            "language",
            "stars",
            "teacher",
            "update_date",

            "teaser",
            "price_sum",
            "discount_percent",
            "lesson_and_doc_count",
            "time",
            "is_certificate",
            "is_save",
        ]

    def get_lesson_and_doc_count(self, obj):
        try:
            lessons = Lesson.objects.filter(course_id=obj.id)
            return {"lesson_count": lessons.count(), "doc_count": lessons.exclude(file__isnull=True).count()}
        except Exception as e:
            print("get_lesson_and_doc_count error: ", e)
            return {"lesson_count": 0, "doc_count": 0}

    def get_is_save(self, obj):
        try:
            request = self.context.get("request", None)
            if student := request.user:
                try:
                    StudentSaveCourse.objects.get(course_id=obj.id, student=student)
                    return True
                except StudentSaveCourse.DoesNotExist:
                    return False
            else:
                return False
        except Exception as e:
            print("error: ", e)
            return False


class LearningOutcomeCourseDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = LearningOutcome
        fields = [
            "description",
            "index",
        ]


class CourseDetailLessonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = [
            "name"
        ]


class CourseDetailCommentSerializer(serializers.ModelSerializer):
    class StudentDataSerializer(serializers.ModelSerializer):
        class Meta:
            model = Students
            fields = [
                "avatar",
                "full_name",
            ]

    student = serializers.SerializerMethodField()

    class Meta:
        model = Comment
        fields = [
            "stars",
            "content",
            "student",
            "date",
        ]

    def get_student(self, obj):
        try:
            return self.StudentDataSerializer(obj.client, many=False, context=self.context).data
        except Exception as e:
            print("CourseDetailCommentSerializer get_student error", e)
            return None


class CourseDetailTeacherSerializer(serializers.ModelSerializer):
    full_name = serializers.CharField(source="teacher.get_full_name")
    comment_count = serializers.SerializerMethodField()
    student_count = serializers.SerializerMethodField()
    course_count = serializers.SerializerMethodField()
    teacher_uuid = serializers.CharField(source="teacher.uuid")

    class Meta:
        model = Course
        fields = [
            "teacher_uuid",
            "full_name",
            "stars",
            "comment_count",
            "student_count",
            "course_count",
        ]

    def get_comment_count(self, obj):
        try:
            return Comment.objects.filter(course_id=obj.id).count()
        except Exception as e:
            return 0

    def get_student_count(self, obj):
        try:
            return 0
        except Exception as e:
            print(e)
            return 0

    def get_course_count(self, obj):
        try:
            return Course.objects.filter(teacher=obj.teacher).count()
        except Exception as e:
            print(e)
            return 0


class RecommendedCourseSerializer(serializers.ModelSerializer):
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
            categories_ids = CourseCategory.objects.filter(course_id=obj.id).values_list("category_id", flat=True)
            categories = Category.objects.filter(id__in=categories_ids)
            return self.CategorySerializer(categories, many=True, context=self.context).data
        except Exception as e:
            print("RecommendedCourseSerializer get_category error: ", e)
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

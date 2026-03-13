from rest_framework import serializers

from courses.models import Course, CourseCategory, CourseTeg, LearningOutcome, Lesson
from directory.models import Category, Teg
from staffs.models import Staff
from students.models import StudentSaveCourse
from v1.directory.serializers.category import CategoryDataSerializer
from v1.directory.serializers.learning_outcome import LearningOutcomeUpdateSerializer
from v1.directory.services import exceptions
from v1.teachers.serializers.teacher import TeacherDateSerializer


class CourseCreateUpdateSerializer(serializers.ModelSerializer):
    categories = serializers.ListSerializer(child=serializers.UUIDField(), write_only=True, required=False)
    tags = serializers.ListSerializer(child=serializers.UUIDField(), write_only=True, required=False)

    class Meta:
        model = Course
        fields = [
            "unique_uuid",
            "title",
            "description",
            "teaser",
            "teacher",
            "cover",
            "discount_percent",
            "language",

            "price_usd",
            "price_sum",

            "categories",
            "tags",
        ]

    def validate(self, attrs):
        categories = self.context.get("request").data.getlist("categories")
        if not categories:
            raise exceptions.CategoriesDoesNotGiveException()

        existing_ids = set(
            [str(c) for c in Category.objects.filter(unique_uuid__in=categories).values_list("unique_uuid", flat=True)]
        )
        missing = set(categories) - existing_ids
        if missing:
            raise exceptions.CourseCategoryIdDoesNotExistException(missing)

        tags = self.context.get("request").data.getlist("tags")
        if not tags:
            raise exceptions.TegDoesNotGiveException()

        existing_ids = set(
            [str(t) for t in Teg.objects.filter(uuid__in=tags).values_list("uuid", flat=True)]
        )
        missing = set(tags) - existing_ids
        if missing:
            raise exceptions.CourseTagIdDoesNotExistException(missing)

        return attrs

    def create(self, validated_data):
        request_data = self.context.get("request").data
        categories = validated_data.pop("categories", None) or request_data.getlist("categories")
        tags = validated_data.pop("tags", None) or request_data.getlist("tags")
        course = super(CourseCreateUpdateSerializer, self).create(validated_data)

        course_category = [CourseCategory(course=course, category=category) for category in
                           Category.objects.filter(unique_uuid__in=categories)]
        CourseCategory.objects.bulk_create(course_category)

        course_tags = [CourseTeg(course=course, teg=tag) for tag in Teg.objects.filter(uuid__in=tags)]
        CourseTeg.objects.bulk_create(course_tags)
        return course

    def update(self, instance, validated_data):
        categories = validated_data.pop("categories", None)

        course = super(CourseCreateUpdateSerializer, self).update(instance, validated_data)
        if categories:
            CourseCategory.objects.filter(course_id=instance.id).delete()
            course_category = [CourseCategory(course_id=instance.id, category_id=r) for r in categories]
            CourseCategory.objects.bulk_create(course_category)

        return course

    def to_representation(self, instance):
        rep = super(CourseCreateUpdateSerializer, self).to_representation(instance)

        if course_category := CourseCategory.objects.filter(course_id=instance.id):
            categories = Category.objects.filter(id__in=course_category.values_list("category_id", flat=True))
            rep['categories'] = CategoryDataSerializer(categories, many=True, context=self.context).data
        else:
            rep['categories'] = None

        if course_tegs := CourseTeg.objects.filter(course_id=instance.id):
            tags = Teg.objects.filter(id__in=course_tegs.values_list("teg_id", flat=True))
            rep['tags'] = None

        else:
            rep['tags'] = None

        return rep


class CourseGetSerializer(serializers.ModelSerializer):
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

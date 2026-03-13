from rest_framework import serializers

from courses.models import Course
from students.models import Students
from transactions.models import Transaction


class TransactionGetSerializer(serializers.ModelSerializer):
    course = serializers.CharField(source="course.title")
    student = serializers.CharField(source="student.full_name")

    class Meta:
        model = Transaction
        fields = [
            "course",
            "student",
            "price_type",
            "payment_price",
            "payment_price_discount",
            "payment_type",
            "create_date",
            "promo_code",
            "status",
            "check_file",
        ]


class TransactionDetailSerializer(serializers.ModelSerializer):

    class CourseDetail(serializers.ModelSerializer):
        class Meta:
            model = Course
            fields = [
                "title",
            ]

    class StudentDetail(serializers.ModelSerializer):
        class Meta:
            model = Students
            fields = [
                "full_name",
                "avatar",
            ]

    course = CourseDetail()
    student = StudentDetail()

    class Meta:
        model = Transaction
        fields = [
            "course",
            "student",
            "payment_price",
            "price_type",
            "payment_price_discount",

            "payment_type",
            "status",
            "create_date",
            "promo_code",
            "status",
            "check_file",
        ]

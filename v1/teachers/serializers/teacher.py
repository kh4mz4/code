from rest_framework import serializers

from staffs.models import Staff


class TeacherDateSerializer(serializers.ModelSerializer):
    full_name = serializers.CharField(source="get_full_name")
    job_type = serializers.DictField(source="get_job_type")

    class Meta:
        model = Staff
        fields = [
            "avatar",
            "full_name",
            "job_type",
        ]

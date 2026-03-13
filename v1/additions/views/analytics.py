import datetime
from dateutil.relativedelta import relativedelta

from core.services.base import BaseAdminViewSet
from core.utils import response
from students.models import Students
from transactions.models import Transaction


class AnalyticViewSet(BaseAdminViewSet):

    def filter_query(self, queryset):

        this_month_end_date = datetime.datetime.now().date()
        last_month_start_date = this_month_end_date - relativedelta(months=3)
        last_month_end_date = this_month_start_date = this_month_end_date - relativedelta(months=2)

        last_query = queryset.filter(
            created_date__gte=datetime.datetime(year=last_month_start_date.year,
                                                month=last_month_start_date.month, day=1),
            created_date__lte=datetime.datetime(year=last_month_end_date.year,
                                                month=last_month_end_date.month, day=1),
        )
        this_query = queryset.filter(
            created_date__gte=datetime.datetime(year=this_month_start_date.year,
                                                month=this_month_start_date.month, day=1),
            created_date__lte=datetime.datetime(year=this_month_end_date.year,
                                                month=this_month_end_date.month, day=1),
        )
        return last_query, this_query

    def get_client(self, request, *args, **kwargs):
        queryset = Students.objects.all()

        last_month_query, this_month_query = self.filter_query(queryset)

        last_month_count = last_month_query.count
        this_month_count = this_month_query.count

        percent = (this_month_count - last_month_count) / last_month_count * 100

        return response.SuccessGetResponse.response({
            "count": queryset.count(),
            "percent": percent
        })

    def get_student(self, request, *args, **kwargs):
        transaction = Transaction.objects.all()

        last_query, this_query = self.filter_query(transaction)

        queryset = Students.objects.filter(id__in=transaction.values_list("student_id", flat=True))

        last_student_count = queryset.filter(id__in=last_query.values_list("student_id", flat=True)).count()
        this_student_count = queryset.filter(id__in=this_query.values_list("student_id", flat=True)).count()

        percent = (this_student_count - last_student_count) / last_student_count * 100

        return response.SuccessGetResponse.response({"count": queryset.count(), "percent": percent})

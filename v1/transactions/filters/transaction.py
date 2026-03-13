from django.db.models import Q
from django_filters import FilterSet, CharFilter

from transactions.models import Transaction


class TransactionFilterSet(FilterSet):
    search = CharFilter(method="search_func")

    class Meta:
        model = Transaction
        fields = [
            "search",
            "status",
            "price_type",
        ]

    def search_func(self, queryset, name, value):
        return queryset.filter(
            Q(course__title__icontains=value) | Q(student__full_name__icontains=value) |
            Q(payment_price__icontains=value) | Q(payment_price_discount__icontains=value)
        )

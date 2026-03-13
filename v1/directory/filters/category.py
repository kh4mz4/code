from django.db.models import Q
from django_filters import FilterSet, CharFilter

from directory.models import Category


class CategoryFilterSet(FilterSet):
    search = CharFilter(method="search_func")

    class Meta:
        model = Category
        fields = [
            "category",
            "is_active",
            "search",
        ]

    def search_func(self, queryset, name, value):
        return queryset.filter(
            Q(name__icontains=value)
        )

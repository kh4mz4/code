from rest_framework import pagination
from rest_framework.response import Response


class BasePagination(pagination.PageNumberPagination):
    page_size = 10
    page_size_query_param = "page_size"

    def get_paginated_response(self, data):
        return Response({
            'next': self.page.next_page_number() if self.page.paginator.num_pages > self.page.number else None,
            'previous': self.page.previous_page_number() if self.page.number > 1 else None,
            'page': self.page.number,
            'page_size': self.page_size,
            'count': self.page.paginator.count,
            'total_pages': self.page.paginator.num_pages,
            'results': data
        })

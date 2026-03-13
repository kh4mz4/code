from drf_yasg.utils import swagger_auto_schema

from courses.models import *
from core.utils import response
from transactions.models import *
from core.services.base import BaseStudentViewSet
from shared.rest_framework.paging import BasePagination
from v1.transactions.serializers import payment as payment_serializer
from v1.transactions.services.check_country import return_country
from v1.transactions.services.generate_url import generate_url


class StudentBuyCourseViewSet(BaseStudentViewSet, BasePagination):

    @swagger_auto_schema(request_body=payment_serializer.PaymentCreateSerializer)
    def buy_course(self, request, *args, **kwargs):
        serializer = payment_serializer.PaymentCreateSerializer(data=request.data, context={"request": self.request})
        if serializer.is_valid(raise_exception=True):
            payment_type = serializer.validated_data.get("payment_type", None)
            course_uuid = serializer.validated_data.get("course", None)
            promo_code_uuid = serializer.validated_data.get("promo_code", None)

            if payment_type not in TransactionType.values:
                return response.PaymentTypeIncorrectResponse.response()

            try:
                _course = Course.objects.get(unique_uuid=course_uuid)
            except Course.DoesNotExist:
                return response.CourseDoesNotExist400Response.response()
            else:
                try:
                    if promo_code_uuid:
                        _promo_code = PromoCode.objects.get(name=promo_code_uuid)
                    else:
                        _promo_code = None
                except PromoCode.DoesNotExist:
                    return response.PromoCodeDoesNotExist400Response.response()
                student = request.student
                country = return_country(request)
                if "UZ" in country:

                    _transaction = Transaction.objects.create(
                        student=student, course=_course, payment_price=_course.price_sum, price_type=PriceType.UZS,
                        payment_price_discount=_course.discount_percent, payment_type=payment_type
                    )

                    _url = generate_url(payment_type=payment_type, order_id=_transaction.transaction_uuid,
                                        amount=_course.price_sum)
                    _transaction.generated_url = _url
                    _transaction.save()

                    # trnasaction = Transaction.objects.create(
                    #     payment_type=payment_type, promo_code=_promo_code, course=_course, student=student,
                    #     payment_price=_course.price_sum, price_type="UZS",
                    #     payment_price_discount=_course.discount_percent
                    #
                    # )
                else:

                    _transaction = Transaction.objects.create(
                        payment_type=payment_type, promo_code=_promo_code, course=_course, student=student,
                        payment_price=_course.price_usd, price_type="USD",
                        payment_price_discount=_course.discount_percent

                    )

                    _url = generate_url(payment_type=payment_type, order_id=_transaction.transaction_uuid,
                                        amount=_course.price_sum)
                response_data = {"url": _url}
                return response.SuccessCreatedResponse.response(response_data)

from django.contrib.gis.geoip2 import GeoIP2


def get_client_ip(request):
    x_forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR")
    if x_forwarded_for:
        ip = x_forwarded_for.split(",")[0]  # birinchi IP haqiqiy bo‘ladi
    else:
        ip = request.META.get("REMOTE_ADDR")
    return ip


def return_country(request):
    try:
        g = GeoIP2()
        country = g.country(get_client_ip(request))

        return country['country_name']
    except Exception as e:
        print(e)
        return "UZ"

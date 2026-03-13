from getmac import get_mac_address
from django.http import JsonResponse


class HandleServerErrorMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        try:
            response = self.get_response(request)
        except Exception as e:
            return JsonResponse({"error": "Something went wrong", "details": f"{e}"}, status=400)

        if response.status_code == 500:
            return JsonResponse(
                {"error": "Error", "message": ""}, status=400
            )
        else:
            try:
                if type(response) != JsonResponse:
                    try:
                        data = response.data
                    except Exception as e:
                        print(e)
                        return response
                    else:
                        if data.get("msg"):
                            return response
                        else:
                            if response.status_code in [204, 400, 200, 201]:
                                data["msg"] = "success"
                                return response
                            else:
                                return response
                else:
                    return response
            except Exception as e:
                print("handleServerErrorMiddleware error: ", e)
                return response


class ActionMiddleware:

    def client_ip(self, request):
        x_forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR")
        if x_forwarded_for:
            return x_forwarded_for.split(",")[0]
        else:
            return request.META.get("REMOTE_ADDR")

    def client_mac_address(self, request):
        client_ip = request.META.get("REMOTE_ADDR")

        try:
            mac_address = get_mac_address(ip=client_ip)
            if mac_address is None:
                mac_address = "MAC address not found"
        except Exception as e:
            print("get_client_mac_address function error: ", e)
            mac_address = "Error retrieving MAC address"

        return mac_address

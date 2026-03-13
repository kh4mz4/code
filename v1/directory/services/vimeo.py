import vimeo
import requests

client_identifier = "21a88fff8a76009175b1b41952efd507d5232827"
client_secrets = "QApyZbjgJrQ6eUpn1ZYz5i60j6ZAr7qACm2PKTD2/4EZgCGdk1K+UbAkZ4NBqXQpNI3DAfZ3tVvD9egrLKFk5EyatJeusT9HDZhfbqNxdZHl+IBQkiRhUI5NV8qT1UHp"
client_token = "dae023aba51f336543edda69db41dcd6"


def get_token():
    auth_url = "https://api.vimeo.com/oauth/authorize/client"
    response = requests.post(data={"grant_type": "client_credentials", "scope": "private"}, url=auth_url, auth=(client_identifier, client_secrets))

    data = response.json()

    # {"access_token": "b4de300c6a893e388e5d26fb366", "token_type": "bearer", "scope": "public",
    # 'app': {'name': 'test_hr', 'uri': '/apps/517914'}}

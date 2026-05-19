import json
import requests


def mostrar_informacion():

    response = requests.get("https://api-colombia.com/api/v1/Country/Colombia")

    country = json.loads(response.content)

    print(f"Nombre: {country['name']}")
    print(f"Descripción: {country['description']}")
    print(f"Código moneda: {country['currencyCode']}")
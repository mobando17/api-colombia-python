import json
import requests


def mostrar_regiones():

    response = requests.get("https://api-colombia.com/api/v1/Region")

    regions = json.loads(response.content)

    for region in regions:

        print(f"Nombre: {region['name']}")
        print(f"Descripción: {region['description']}")
        print("*" * 40)
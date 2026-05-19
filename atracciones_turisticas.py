import json
import requests


def mostrar_atracciones():

    response = requests.get("https://api-colombia.com/api/v1/TouristicAttraction")

    attractions = json.loads(response.content)

    for attraction in attractions:

        print(f"Nombre: {attraction['name']}")
        print(f"Descripción: {attraction['description']}")
        print(f"Ciudad: {attraction['city']['name']}")
        print("*" * 40)
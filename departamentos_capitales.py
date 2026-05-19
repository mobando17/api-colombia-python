import json
import requests


def mostrar_departamentos():

    response = requests.get("https://api-colombia.com/api/v1/Department")

    departments = json.loads(response.content)

    for department in departments:

        print(f"Departamento: {department['name']}")
        print(f"Descripción: {department['description']}")

        if department['cityCapital'] is not None:

            print(f"Capital: {department['cityCapital']['name']}")
            print(f"Descripción capital: {department['cityCapital']['description']}")

        print("*" * 50)

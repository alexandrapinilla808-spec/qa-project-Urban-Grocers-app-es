

# Proyecto Urban Grocers - Automatización de pruebas API

## Descripción del proyecto

Este proyecto tiene como objetivo automatizar las pruebas del
campo `name` durante la creación de kits personales en la API
de Urban Grocers.

Se implementaron nueve pruebas automatizadas, incluyendo
casos positivos y negativos, para verificar el cumplimiento
de los requisitos establecidos.

## Tecnologías utilizadas

- Python
- Pytest
- Requests
- PyCharm
- Git y GitHub

## Requisitos previos

- Tener Python instalado.
- Tener un servidor de Urban Grocers activo.
- Actualizar la URL del servidor en `configuration.py`.

## Instalación de dependencias

Ejecutar en la terminal:

    pip install requests pytest

## Ejecución de las pruebas

Ejecutar desde la carpeta raíz del proyecto:

    python -m pytest create_kit_name_kit_test.py -v

## Resultados

Durante la ejecución se obtuvieron los siguientes resultados:

- 9 pruebas ejecutadas.
- 5 pruebas aprobadas.
- 4 pruebas fallidas.

Las pruebas fallidas identifican comportamientos de la API
que no cumplen con los requisitos esperados.

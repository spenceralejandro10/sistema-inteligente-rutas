# Sistema Inteligente de Rutas – Python

Este proyecto corresponde al desarrollo de un sistema inteligente basado en conocimiento para calcular la mejor ruta entre dos estaciones dentro de un sistema de transporte masivo. Fue desarrollado como parte de la actividad académica del curso de Inteligencia Artificial.

## Autor
David Alejandro Spencer  
Universidad Iberoamericana

## Descripción del proyecto
El programa implementa un sistema basado en reglas y un algoritmo de búsqueda (Dijkstra) para determinar la mejor ruta entre dos puntos definidos dentro de una red de estaciones. La base de conocimiento está representada como una serie de reglas lógicas que describen las conexiones entre estaciones y sus costos.  

El usuario puede consultar las estaciones disponibles y solicitar la búsqueda de la mejor ruta proporcionando la estación inicial y la estación destino.

## Archivos incluidos
- `route_finder.py` – Archivo principal del sistema inteligente. Contiene la base de conocimiento, la lógica de búsqueda y la interfaz por consola.
- `README.md` – Documento explicativo del funcionamiento del software.
- - `imagen funcionamiento` –imagen funcionamiento

## Requisitos
- Python 3.10 o superior

## Cómo ejecutar el programa
1. Descargar el repositorio.
2. Abrir una terminal en la carpeta del proyecto.
3. Ejecutar el siguiente comando:


4. El sistema solicitará las estaciones de inicio y destino. Estas deben coincidir con las disponibles en la base de conocimiento.

## Funcionamiento general
El programa:
- Carga una base de conocimiento de estaciones y rutas.
- Solicita al usuario ingresar el punto de partida y el punto de llegada.
- Ejecuta un algoritmo de búsqueda para identificar la ruta con menor costo.
- Muestra la secuencia de estaciones que forman el recorrido óptimo.

Este repositorio contiene únicamente el código fuente y la documentación técnica. El informe académico, las evidencias y el video correspondiente a la actividad están incluidos aparte en el documento PDF solicitado para la entrega.



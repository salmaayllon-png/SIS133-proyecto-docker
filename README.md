# Organizador de Tareas Universitarias

Proyecto final Docker, SIS-133 Arquitectura Computacional y Sistemas Operativos (UCB San Pablo).

Aplicación web para registrar tareas por materia, fecha de entrega y estado.

## Contenedores

| Servicio | Imagen | Puerto |
|---|---|---|
| frontend | nginx:alpine + index.html | 8080 |
| backend | python:3.12-slim + Flask | 5000 |
| db | mysql:8.0 | no publicado |
| adminer | adminer | 8081 |

## Ejecutar

Construyendo las imágenes:

    docker compose up -d --build

Usando las imágenes publicadas en Docker Hub (zumxun):

    docker compose -f docker-compose.prod.yml up -d

Página: http://localhost:8080. Adminer: http://localhost:8081.
Las claves incluidas son solo de práctica.

## Integrantes

Salma Ayllon, Aldo Tito Tola Pinedo, Fanny Wendy Chino Condori, Carol Rashel Ticona Espinoza, Jhostin Daniel Kapquequi Huacani.

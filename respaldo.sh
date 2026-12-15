#!/bin/sh
# Uso: sh respaldo.sh TU_USUARIO amd64   (o arm64, segun el OTRO equipo)
set -e
U="${1:?Falta el usuario}"; A="${2:?Falta amd64 o arm64}"
IMGS="$U/organizador-backend:1.0 $U/organizador-frontend:1.0 mysql:8.0 adminer:latest"
for i in $IMGS; do docker pull --platform "linux/$A" "$i"; done
docker save --platform "linux/$A" -o "organizador-$A.tar" $IMGS
echo "Creado organizador-$A.tar"

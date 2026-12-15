#!/bin/sh
# Uso: sh publicar.sh TU_USUARIO   (antes: docker login)
set -e
U="${1:?Uso: sh publicar.sh TU_USUARIO}"
docker buildx inspect organizador >/dev/null 2>&1 || docker buildx create --name organizador
for s in backend frontend; do
  docker buildx build --builder organizador --platform linux/amd64,linux/arm64 \
    -t "$U/organizador-$s:1.0" --push "./$s"
done
echo "USUARIO=$U" > .env
echo "Listo. Revisa en Docker Hub que cada imagen tenga amd64 y arm64."

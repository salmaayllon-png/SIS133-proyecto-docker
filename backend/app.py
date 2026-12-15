# Backend del Organizador de Tareas: API que conecta la pagina web con MySQL
import os
import time

import pymysql
from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # permite que la pagina (puerto 8080) llame a esta API (puerto 5000)

ESTADOS = ("pendiente", "en_progreso", "hecha")


def conectar():
    """Abre una conexion a MySQL. Reintenta porque la base tarda en arrancar."""
    for intento in range(10):
        try:
            return pymysql.connect(
                host=os.environ.get("MYSQL_HOST", "db"),
                user=os.environ.get("MYSQL_USER", "app"),
                password=os.environ.get("MYSQL_PASSWORD", "app123"),
                database=os.environ.get("MYSQL_DATABASE", "organizador"),
                charset="utf8mb4",
                autocommit=True,  # guarda los cambios sin llamar a commit
                cursorclass=pymysql.cursors.DictCursor,  # filas como diccionarios
            )
        except pymysql.err.OperationalError:
            if intento == 9:
                raise
            time.sleep(2)


def consultar(sql, datos=()):
    """Ejecuta una consulta y devuelve (filas, id_nuevo, filas_afectadas)."""
    conexion = conectar()
    try:
        with conexion.cursor() as cursor:
            cursor.execute(sql, datos)  # los %s evitan inyeccion SQL
            return cursor.fetchall(), cursor.lastrowid, cursor.rowcount
    finally:
        conexion.close()


def leer_tarea():
    """Lee y revisa el JSON que manda el formulario."""
    d = request.get_json(silent=True) or {}
    titulo = (d.get("titulo") or "").strip()
    estado = d.get("estado") or "pendiente"
    if not titulo:
        return None, "El titulo es obligatorio"
    if estado not in ESTADOS:
        return None, "Estado no valido"
    valores = (titulo, d.get("descripcion"), d.get("fecha_entrega") or None,
               estado, d.get("materia_id") or None)
    return valores, None


@app.get("/api/salud")
def salud():
    return jsonify({"ok": True})


@app.get("/api/materias")
def listar_materias():
    filas, _, _ = consultar("SELECT id, nombre, codigo FROM materia ORDER BY nombre")
    return jsonify(list(filas))


@app.get("/api/tareas")
def listar_tareas():
    filas, _, _ = consultar(
        "SELECT t.id, t.titulo, t.descripcion, t.fecha_entrega, t.estado, "
        "t.materia_id, m.nombre AS materia_nombre "
        "FROM tarea t LEFT JOIN materia m ON m.id = t.materia_id "
        "ORDER BY t.fecha_entrega, t.id"
    )
    for fila in filas:
        if fila["fecha_entrega"]:
            fila["fecha_entrega"] = fila["fecha_entrega"].isoformat()  # fecha a texto
    return jsonify(list(filas))


@app.post("/api/tareas")
def crear_tarea():
    valores, error = leer_tarea()
    if error:
        return jsonify({"error": error}), 400
    _, nuevo_id, _ = consultar(
        "INSERT INTO tarea (titulo, descripcion, fecha_entrega, estado, materia_id) "
        "VALUES (%s, %s, %s, %s, %s)", valores)
    return jsonify({"id": nuevo_id}), 201


@app.put("/api/tareas/<int:id>")
def editar_tarea(id):
    valores, error = leer_tarea()
    if error:
        return jsonify({"error": error}), 400
    consultar(
        "UPDATE tarea SET titulo=%s, descripcion=%s, fecha_entrega=%s, "
        "estado=%s, materia_id=%s WHERE id=%s", valores + (id,))
    return jsonify({"ok": True})


@app.delete("/api/tareas/<int:id>")
def borrar_tarea(id):
    consultar("DELETE FROM tarea WHERE id=%s", (id,))
    return jsonify({"ok": True})


if __name__ == "__main__":
    # 0.0.0.0 es necesario para recibir peticiones desde fuera del contenedor
    app.run(host="0.0.0.0", port=5000)

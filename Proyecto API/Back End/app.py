# Flask REST API - CRUD para tabla "formularios"
# Endpoints:
#   GET    /formularios   -> Lista todos los registros
#   POST   /formularios   -> Crea un nuevo registro

from flask import Flask, request, jsonify
from flask_cors import CORS  # Permite peticiones desde el frontend
from db import query

app = Flask(__name__)
CORS(app)  # Habilita CORS para todos los origenes


# ------------------------------------------------------------
# GET /formularios
# Devuelve todos los registros de la tabla ordenados por fecha
# ------------------------------------------------------------
@app.route("/formularios", methods=["GET"])
def get_formularios():
    """
    Consulta: SELECT * FROM formularios ORDER BY fecha_creacion DESC
    Convierte el resultado a JSON y lo devuelve.
    """
    try:
        resultados = query("SELECT * FROM formularios ORDER BY fecha_creacion DESC;")
        return jsonify(resultados), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ------------------------------------------------------------
# POST /formularios
# Crea un nuevo formulario con los datos enviados en el body
# ------------------------------------------------------------
@app.route("/formularios", methods=["POST"])
def create_formulario():
    """
    Espera un JSON con los campos:
      - nombre (requerido)
      - email  (requerido)
      - asunto (opcional)
      - mensaje (opcional)

    Inserta en la tabla y devuelve el registro creado.
    """
    data = request.get_json()

    # Validar que los campos obligatorios esten presentes
    if not data.get("nombre") or not data.get("email"):
        return jsonify({"error": "Los campos 'nombre' y 'email' son obligatorios"}), 400

    try:
        sql = """
            INSERT INTO formularios (nombre, email, asunto, mensaje)
            VALUES (%s, %s, %s, %s)
            RETURNING *;
        """
        params = (
            data["nombre"],
            data["email"],
            data.get("asunto"),
            data.get("mensaje")
        )
        resultado = query(sql, params)
        return jsonify(resultado[0]), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ------------------------------------------------------------
# Punto de entrada: ejecuta el servidor en modo debug
# ------------------------------------------------------------
if __name__ == "__main__":
    app.run(debug=True, port=5001)

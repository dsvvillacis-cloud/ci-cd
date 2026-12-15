from flask import Flask

app = Flask(__name__)

@app.route("/")
def inicio():
    return """
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Taller Docker - Tarea 7</title>
        <style>
            body { font-family: 'Segoe UI', sans-serif; background-color: #f4f6f9; text-align: center; padding: 50px; }
            .card { background: white; border-radius: 12px; padding: 40px; box-shadow: 0 4px 12px rgba(0,0,0,0.1); display: inline-block; }
            h1 { color: #0db7ed; }
            .badge { background: #28a745; color: white; padding: 6px 14px; border-radius: 20px; font-weight: bold; }
        </style>
    </head>
    <body>
        <div class="card">
            <h1>¡Hola Mundo con Docker y Flask!</h1>
            <p><strong>Estudiante:</strong> Dennis Santiago Villacis Vasquez</p>
            <span class="badge">Ejecutándose en contenedor Docker (v1)</span>
        </div>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
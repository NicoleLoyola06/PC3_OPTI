"""
database.py
Manejo de la base de datos SQLite: estudiantes y asistencias.
"""

import sqlite3
from datetime import datetime

DB_NAME = "asistencia.db"


def conectar():
    return sqlite3.connect(DB_NAME)


def crear_tablas():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS estudiantes (
            id INTEGER PRIMARY KEY,
            codigo TEXT UNIQUE NOT NULL,
            nombres TEXT NOT NULL,
            apellidos TEXT NOT NULL,
            fecha_registro TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS asistencias (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            estudiante_id INTEGER NOT NULL,
            fecha TEXT NOT NULL,
            hora TEXT NOT NULL,
            FOREIGN KEY (estudiante_id) REFERENCES estudiantes(id),
            UNIQUE(estudiante_id, fecha)
        )
    """)
    conn.commit()
    conn.close()


def registrar_estudiante(codigo, nombres, apellidos):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT OR IGNORE INTO estudiantes (codigo, nombres, apellidos) VALUES (?, ?, ?)",
        (codigo, nombres, apellidos)
    )
    conn.commit()

    cursor.execute("SELECT id FROM estudiantes WHERE codigo = ?", (codigo,))
    estudiante_id = cursor.fetchone()[0]
    conn.close()
    return estudiante_id


def obtener_estudiante_por_id(id_numerico):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, codigo, nombres, apellidos FROM estudiantes WHERE id = ?",
        (id_numerico,)
    )
    row = cursor.fetchone()
    conn.close()
    return row


def registrar_asistencia(estudiante_id):
    """Registra la asistencia del día. Devuelve False si ya estaba marcada hoy."""
    conn = conectar()
    cursor = conn.cursor()
    hoy = datetime.now().strftime("%Y-%m-%d")
    hora = datetime.now().strftime("%H:%M:%S")
    try:
        cursor.execute(
            "INSERT INTO asistencias (estudiante_id, fecha, hora) VALUES (?, ?, ?)",
            (estudiante_id, hoy, hora)
        )
        conn.commit()
        marcado = True
    except sqlite3.IntegrityError:
        marcado = False  # Ya se había registrado asistencia hoy
    conn.close()
    return marcado


def reporte_diario(fecha=None):
    conn = conectar()
    cursor = conn.cursor()
    if fecha is None:
        fecha = datetime.now().strftime("%Y-%m-%d")
    cursor.execute("""
        SELECT e.codigo, e.apellidos, e.nombres, a.hora
        FROM asistencias a
        JOIN estudiantes e ON a.estudiante_id = e.id
        WHERE a.fecha = ?
        ORDER BY a.hora
    """, (fecha,))
    resultados = cursor.fetchall()
    conn.close()
    return resultados
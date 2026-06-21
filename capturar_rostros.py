"""
1_capturar_rostros.py
Registra un nuevo estudiante: pide sus datos y captura 30 muestras
de su rostro usando la webcam y un detector Haar Cascade de OpenCV.
"""

import os
import cv2

from database import crear_tablas, registrar_estudiante

MUESTRAS_OBJETIVO = 30


def capturar_rostros():
    crear_tablas()

    codigo = input("Código de estudiante: ").strip()
    nombres = input("Nombres: ").strip()
    apellidos = input("Apellidos: ").strip()

    estudiante_id = registrar_estudiante(codigo, nombres, apellidos)

    carpeta = f"dataset/{estudiante_id}_{apellidos}_{nombres}".replace(" ", "_")
    os.makedirs(carpeta, exist_ok=True)

    detector = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )
    cam = cv2.VideoCapture(0)
    cam.set(3, 640)
    cam.set(4, 480)

    print(f"\nMirando a la cámara... capturando {MUESTRAS_OBJETIVO} muestras del rostro.")
    print("Presiona 'q' para salir antes de completar.\n")

    contador = 0
    while True:
        ret, frame = cam.read()
        if not ret:
            print("No se pudo acceder a la cámara.")
            break

        gris = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        rostros = detector.detectMultiScale(gris, scaleFactor=1.2, minNeighbors=5)

        for (x, y, w, h) in rostros:
            contador += 1
            cv2.imwrite(f"{carpeta}/{contador}.jpg", gris[y:y + h, x:x + w])
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            cv2.putText(
                frame, f"Muestra {contador}/{MUESTRAS_OBJETIVO}",
                (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2
            )

        cv2.imshow("Registro de rostro - presiona q para salir", frame)

        if cv2.waitKey(1) & 0xFF == ord('q') or contador >= MUESTRAS_OBJETIVO:
            break

    print(f"\n{contador} muestras guardadas para {nombres} {apellidos} (ID interno: {estudiante_id}).")
    cam.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    capturar_rostros()
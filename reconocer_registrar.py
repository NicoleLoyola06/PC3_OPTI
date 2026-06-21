"""
3_reconocer_y_registrar.py
Activa la cámara, reconoce rostros usando el modelo LBPH entrenado
y registra automáticamente la asistencia en SQLite (una vez por
estudiante por día).
"""

import cv2

from database import crear_tablas, obtener_estudiante_por_id, registrar_asistencia

UMBRAL_CONFIANZA = 65  # Menor valor = más exigente. Ajustar según pruebas.


def iniciar_reconocimiento():
    crear_tablas()

    reconocedor = cv2.face.LBPHFaceRecognizer_create()
    reconocedor.read("trainer/trainer.yml")

    detector = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )
    cam = cv2.VideoCapture(0)
    cam.set(3, 640)
    cam.set(4, 480)

    marcados_en_sesion = set()

    print("Sistema de asistencia activo. Presiona 'q' para salir.")

    while True:
        ret, frame = cam.read()
        if not ret:
            break

        gris = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        rostros = detector.detectMultiScale(gris, scaleFactor=1.2, minNeighbors=5)

        for (x, y, w, h) in rostros:
            id_predicho, confianza = reconocedor.predict(gris[y:y + h, x:x + w])
            etiqueta = "Desconocido"
            color = (0, 0, 255)

            if confianza < UMBRAL_CONFIANZA:
                estudiante = obtener_estudiante_por_id(id_predicho)
                if estudiante:
                    _, codigo, nombres, apellidos = estudiante
                    etiqueta = f"{nombres} {apellidos}"
                    color = (0, 255, 0)

                    if id_predicho not in marcados_en_sesion:
                        marcado = registrar_asistencia(id_predicho)
                        marcados_en_sesion.add(id_predicho)
                        if marcado:
                            print(f"Asistencia registrada: {codigo} - {etiqueta}")
                        else:
                            print(f"{etiqueta} ya tenía asistencia registrada hoy.")

            cv2.rectangle(frame, (x, y), (x + w, y + h), color, 2)
            cv2.putText(frame, etiqueta, (x, y - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

        cv2.imshow("Control de Asistencia - Reconocimiento Facial", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cam.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    iniciar_reconocimiento()
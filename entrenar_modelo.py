"""
2_entrenar_modelo.py
Entrena un reconocedor facial LBPH con todas las imágenes guardadas
en dataset/ y exporta el modelo a trainer/trainer.yml.
"""

import os
import cv2
import numpy as np

DATASET_DIR = "dataset"
MODELO_SALIDA = "trainer/trainer.yml"


def entrenar_modelo():
    reconocedor = cv2.face.LBPHFaceRecognizer_create()

    rostros = []
    ids = []

    for carpeta_estudiante in os.listdir(DATASET_DIR):
        ruta_carpeta = os.path.join(DATASET_DIR, carpeta_estudiante)
        if not os.path.isdir(ruta_carpeta):
            continue

        # El nombre de carpeta es "{id}_{apellidos}_{nombres}"
        id_estudiante = int(carpeta_estudiante.split("_")[0])

        for archivo in os.listdir(ruta_carpeta):
            ruta_imagen = os.path.join(ruta_carpeta, archivo)
            imagen = cv2.imread(ruta_imagen, cv2.IMREAD_GRAYSCALE)
            if imagen is None:
                continue
            rostros.append(imagen)
            ids.append(id_estudiante)

    if not rostros:
        print("No se encontraron rostros en 'dataset/'. Registra estudiantes primero "
              "con 1_capturar_rostros.py")
        return

    os.makedirs("trainer", exist_ok=True)
    reconocedor.train(rostros, np.array(ids))
    reconocedor.write(MODELO_SALIDA)

    print(f"Modelo entrenado con {len(rostros)} imágenes de {len(set(ids))} estudiante(s).")
    print(f"Guardado en: {MODELO_SALIDA}")


if __name__ == "__main__":
    entrenar_modelo()
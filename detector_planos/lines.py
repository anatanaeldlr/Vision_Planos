import cv2
import numpy as np

def detectar_lineas(bordes, imagen):

    img = imagen.copy()

    lineas = cv2.HoughLinesP(
        bordes,
        1,
        np.pi/180,
        threshold=80,
        minLineLength=60,
        maxLineGap=10
    )

    lista_lineas = []

    if lineas is not None:
        for linea in lineas:
            x1, y1, x2, y2 = linea[0]

            longitud = np.hypot(x2 - x1, y2 - y1)

            if longitud > 80:
                lista_lineas.append([x1, y1, x2, y2])

    lineas_filtradas = []

    for linea in lista_lineas:
        repetir = False
        for l in lineas_filtradas:
            if np.linalg.norm(np.array(linea) - np.array(l)) < 30:
                repetir = True
                break
        if not repetir:
            lineas_filtradas.append(linea)

    for x1, y1, x2, y2 in lineas_filtradas:
        cv2.line(img, (x1, y1), (x2, y2), (255, 0, 255), 3)

    return img, lineas_filtradas
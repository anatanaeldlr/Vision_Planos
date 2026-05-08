import cv2
import numpy as np

def detectar_esquinas(gris, imagen_color):

    img = imagen_color.copy()

    esquinas = cv2.goodFeaturesToTrack(
        gris,
        maxCorners=100,
        qualityLevel=0.01,
        minDistance=10
    )

    if esquinas is not None:
        esquinas = np.int32(esquinas)

        for e in esquinas:
            x, y = e.ravel()
            cv2.circle(img, (x, y), 5, (0,255,0), -1)

    return img
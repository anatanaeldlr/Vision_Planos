import cv2
import numpy as np


def interseccion(l1, l2):

    x1,y1,x2,y2 = l1
    x3,y3,x4,y4 = l2

    denom = (x1-x2)*(y3-y4)-(y1-y2)*(x3-x4)

    if denom == 0:
        return None

    px = ((x1*y2-y1*x2)*(x3-x4)-(x1-x2)*(x3*y4-y3*x4))/denom
    py = ((x1*y2-y1*x2)*(y3-y4)-(y1-y2)*(x3*y4-y3*x4))/denom

    return int(px), int(py)


def angulo(l):
    x1,y1,x2,y2 = l
    return np.degrees(np.arctan2(y2-y1,x2-x1))


def hay_pared(gris, x, y, radio=8):

    h, w = gris.shape

    x1 = max(0, x-radio)
    x2 = min(w, x+radio)
    y1 = max(0, y-radio)
    y2 = min(h, y+radio)

    zona = gris[y1:y2, x1:x2]

    if zona.size == 0:
        return False

    return np.mean(zona) < 200


def agrupar_puntos(puntos, distancia=25):

    grupos = []

    for p in puntos:
        agregado = False

        for g in grupos:
            if np.linalg.norm(p-g) < distancia:
                g[:] = (g+p)//2
                agregado = True
                break

        if not agregado:
            grupos.append(p.copy())

    return grupos


def detectar_intersecciones(imagen, lineas, gris):

    puntos = []

    margen = 30

    for i in range(len(lineas)):
        for j in range(i+1,len(lineas)):

            a1 = angulo(lineas[i])
            a2 = angulo(lineas[j])

            if abs(abs(a1-a2)-90) > 15:
                continue

            p = interseccion(lineas[i], lineas[j])

            if p is None:
                continue

            x,y = p

            if not (margen < x < imagen.shape[1]-margen and
                    margen < y < imagen.shape[0]-margen):
                continue

            if not hay_pared(gris, x, y):
                continue

            puntos.append(np.array([x,y]))

    puntos = agrupar_puntos(puntos)

    img = imagen.copy()

    for x,y in puntos:
        cv2.circle(img,(int(x),int(y)),7,(0,0,255),-1)

    return img
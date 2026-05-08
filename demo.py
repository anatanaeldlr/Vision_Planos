from detector_planos.preprocessing import *
from detector_planos.edges import *
from detector_planos.lines import *
from detector_planos.intersections import *
from detector_planos.corners import *
from detector_planos.visualize import *

import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

ruta_imagen = os.path.join(BASE_DIR,"data","plano3.jpg")

img = cargar_imagen(ruta_imagen)

gris = convertir_gris(img)
filtrada = filtrar_ruido(gris)
th = umbralizar(filtrada)

bordes = detectar_bordes(th)

imagen_lineas, lista_lineas = detectar_lineas(bordes, img)

imagen_inter = detectar_intersecciones(imagen_lineas, lista_lineas, gris)

resultado = detectar_esquinas(gris, imagen_inter)

mostrar(resultado)
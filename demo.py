from detector_planos.preprocessing import *
from detector_planos.edges import *
from detector_planos.lines import *
from detector_planos.intersections import *
from detector_planos.corners import *
from detector_planos.visualize import *
import cv2
import os

img = cv2.imread('C:/Users/crist/Downloads/plano.jpg')
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

gris = convertir_gris(img)
filtrada = filtrar_ruido(gris)
th = umbralizar(filtrada)

bordes = detectar_bordes(th)

imagen_lineas, lista_lineas = detectar_lineas(bordes, img)

imagen_inter = detectar_intersecciones(imagen_lineas, lista_lineas, gris)

resultado = detectar_esquinas(gris, imagen_inter)

mostrar(resultado)

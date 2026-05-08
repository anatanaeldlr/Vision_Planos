import cv2
import numpy as np

def cargar_imagen(ruta):
    img = cv2.imread(ruta)
    return img

def convertir_gris(img):
    return cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

def filtrar_ruido(img):
    return cv2.GaussianBlur(img, (5,5), 0)

def umbralizar(img):
    _, th = cv2.threshold(img, 120, 255, cv2.THRESH_BINARY)
    return th
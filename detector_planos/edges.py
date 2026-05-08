import cv2

def detectar_bordes(img):
    bordes = cv2.Canny(img, 50, 150)
    return bordes
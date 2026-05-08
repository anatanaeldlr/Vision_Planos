import cv2
import numpy as np

def corregir_inclinacion(img):

    h, w = img.shape[:2]

    pts1 = np.float32([[50,50],[w-50,50],[50,h-50]])
    pts2 = np.float32([[10,100],[w-100,50],[100,h-100]])

    M = cv2.getAffineTransform(pts1, pts2)

    corregida = cv2.warpAffine(img, M, (w,h))

    return corregida
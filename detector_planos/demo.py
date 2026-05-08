from detector_planos.preprocessing import *
from detector_planos.edges import *
from detector_planos.lines import *
from detector_planos.corners import *
from detector_planos.visualize import *

img = cargar_imagen("imagenes/plano.png")

gris = convertir_gris(img)
filtrada = filtrar_ruido(gris)
th = umbralizar(filtrada)

bordes = detectar_bordes(th)

lineas = detectar_lineas(bordes, img)
resultado = detectar_esquinas(gris, lineas)

mostrar(resultado)
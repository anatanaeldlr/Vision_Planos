import matplotlib.pyplot as plt

def mostrar(img, titulo="Resultado"):
    plt.imshow(img[:,:,::-1])
    plt.title(titulo)
    plt.axis("off")
    plt.show()
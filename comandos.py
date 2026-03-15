# Para interactuar con el sistema operativo
import os

os.mkdir("carpeta")
os.remove("archivo.txt")

print("Directorio actual:", os.getcwd())
print("Archivos en esta carpeta:", os.listdir())
os.system("cls")
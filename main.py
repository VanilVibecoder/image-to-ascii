import pathlib

from PIL import Image

fp = input("Введите путь файла: ")
path_obj = pathlib.Path(fp)


img = Image.open(fp, mode="r", formats=None)

width = img.width #ширина
height = img.height #высота
size = width * height # размерность
mode = img.mode # формат пикселей (rgb и тд)

print(width, height, size, mode)

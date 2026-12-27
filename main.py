import pathlib
import sys

from PIL import Image

fp = input("Введите путь файла: ")
path_obj = pathlib.Path(fp)

try:
    img = Image.open(fp, mode="r", formats=None)
except FileNotFoundError:
    print("Файл не найден!")
    sys.exit("Ошибка!")


width = img.width  # ширина
height = img.height  # высота
size = width * height  # размерность
mode = img.mode  # формат пикселей (rgb и тд)
# print(width, height, size, mode)

new_width = 80
new_height = round((new_width * height) / (width * 2))

if not new_height:
    new_height = 1

# print(new_height)

resized_img = img.resize((new_width, new_height), resample=Image.Resampling.LANCZOS)
rgb_img = resized_img.convert("RGB")

pixels = list(
    rgb_img.getdata()
)  # извлекаем все пиксели из картинки и делаем из них список обычный
# print(pixels)


grid = []  # все строки картинки
for y in range(new_height):
    row = []  # пустой список для строчки
    for x in range(new_width):  # идем слева направо
        r, g, b = pixels[
            y * new_width + x
        ]  # складываем пиксели, это внутри прохода по клеткам
        row.append((r, g, b))
    grid.append(row)

intensities = []
for row in grid:
    for r, g, b in row:
        intensity = (r + g + b) // 3
        intensities.append(intensity)

new_lst_ascii = []
for i in intensities:
    if 0 <= i <= 84:
        symbol = "@"
    elif 85 <= i <= 170:
        symbol = "*"
    elif 171 <= i <= 255:
        symbol = "."
    new_lst_ascii.append(symbol)
# print(new_lst_ascii)


for y in range(new_height):  # берём новую строчку в тетради
    for x in range(new_width):  #  заполняем строчку слева направо
        symbol = new_lst_ascii[y * new_width + x]

        print(symbol, end="")  # печатаем символ вплотную к предыдущему
    print()

import os
import time
from multiprocessing import Pool
from PIL import Image, ImageDraw

NUM_IMAGES = 100
SOURCE_DIR = r"D:\python\first"
OUTPUT_DIR = r"D:\python\second"
TARGET_SIZE = (800, 600)

def create_images():
    if not os.path.exists(SOURCE_DIR):
        os.makedirs(SOURCE_DIR)
        print(f"Начинается генерация {NUM_IMAGES} картинок.")
        for i in range(NUM_IMAGES):
            img = Image.new("RGB", (1200, 1600), color = (i * 10 % 255, 100, 150))
            draw = ImageDraw.Draw(img)
            draw.rectangle([50, 50, 400, 400], fill = "yellow")
            draw.text((60, 60), f"Изображение №{i}", fill = "black")

            img.save(os.path.join(SOURCE_DIR, f"img_{i}.jpg"))
        print("Изображения были созданы")

def edit_image(filename):
    try:
        img_path = os.path.join(SOURCE_DIR, filename)
        with Image.open(img_path) as img:
            img = img.transpose(Image.ROTATE_270)
            img = img.resize(TARGET_SIZE, resample=Image.LANCZOS)
            img = img.convert("L")
            output_path = os.path.join(OUTPUT_DIR, f"out_{filename}")
            img.save(output_path)

    except Exception as e:
        print("Ошибка в обработке файла")

def run_sequentially(file_list):
    for filename in file_list:
        edit_image(filename)

def run_parrallel(file_list):
    with Pool() as pool:
        pool.map(edit_image, file_list)

if __name__ == "__main__":
    create_images()

    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)

    files = [f for f in os.listdir(SOURCE_DIR) if f.endswith(".jpg")]

    start_seq = time.perf_counter()
    run_sequentially(files)
    end_seq = time.perf_counter()
    time_seq = end_seq - start_seq
    print(f"Послежовательная обработка завершилась за {time_seq:4f} секунд")

    start_par = time.perf_counter()
    run_parrallel(files)
    end_par = time.perf_counter()
    time_par = end_par - start_par
    print(f"Параллельная обработка завершилась за {time_par:4f} секунд.")
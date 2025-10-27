import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt
import os

def count_logs(image_path, show_result=True):
    """
    Подсчитывает количество бревен на изображении
    """
    # Загружаем изображение
    img_bgr = cv.imread(image_path)
    if img_bgr is None:
        print(f"Ошибка: Не удалось загрузить изображение {image_path}")
        return 0
    
    # Преобразуем в RGB для корректного отображения
    img_rgb = cv.cvtColor(img_bgr, cv.COLOR_BGR2RGB)

    hsv = cv.cvtColor(img_rgb, cv.COLOR_RGB2HSV)
    
    # Определяем диапазон коричневого цвета для бревен
    lower_brown = np.array([10, 50, 20])
    upper_brown = np.array([25, 255, 200])

    brown_mask = cv.inRange(hsv, lower_brown, upper_brown)

    brown_mask = cv.blur(brown_mask, (3, 3))
    
    # Обнаруживаем окружности с помощью преобразования Хафа
    detected_circles = cv.HoughCircles(
        brown_mask,
        cv.HOUGH_GRADIENT,
        1,
        25,
        param1=100,
        param2=35,
        minRadius=8,
        maxRadius=80
    )
    
    logs_count = 0
    result_image = img_rgb.copy()
    
    if detected_circles is not None:
        detected_circles = np.uint16(np.around(detected_circles))
        
        for points in detected_circles[0, :]:
            a, b, r = points[0], points[1], points[2]
            
            # Рисуем окружность зеленым цветом
            cv.circle(result_image, (a, b), r, (0, 255, 0), 2)
            
            # Рисуем центр красной точкой
            cv.circle(result_image, (a, b), 1, (255, 0, 0), 3)
            
            logs_count += 1
    
    # Выводим результат
    print(f"Количество бревен на изображении {os.path.basename(image_path)}: {logs_count}")
    
    # Показываем результат, если требуется
    if show_result:
        plt.figure(figsize=(12, 8))
        plt.subplot(1, 2, 1)
        plt.imshow(img_rgb)
        plt.title("Исходное изображение")
        plt.axis('off')
        
        plt.subplot(1, 2, 2)
        plt.imshow(result_image)
        plt.title(f"Обнаружено бревен: {logs_count}")
        plt.axis('off')
        
        plt.tight_layout()
        plt.show()
    
    return logs_count

def process_all_logs_images(folder_path="logs"):
    """
    Обрабатывает все изображения с бревнами в папке
    """
    results = {}
    
    if not os.path.exists(folder_path):
        print(f"Папка {folder_path} не найдена")
        return results
    
    # Получаем список всех изображений в папке
    image_files = [f for f in os.listdir(folder_path) if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
    
    for image_file in sorted(image_files):
        image_path = os.path.join(folder_path, image_file)
        count = count_logs(image_path, show_result=False)
        results[image_file] = count
    
    return results


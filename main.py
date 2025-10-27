import cv2 as cv
import numpy as np
from logs_counter import process_all_logs_images
from pipes_counter import process_all_pipes_images

def main():
    """
    Основная функция программы
    """
    while True:
        print("Выберите действие:")
        print("1. Подсчитать бревна на всех изображениях")
        print("2. Подсчитать трубы на всех изображениях")
        print("3. Выход")
        
        choice = input("\nВведите номер действия (1-3): ").strip()
        
        if choice == "1":
            results = process_all_logs_images()
            
        elif choice == "2":
            results = process_all_pipes_images()
            
        elif choice == "3":
            break
            
        else:
            print("Неверный выбор. Введите число от 1 до 3.")


if __name__ == "__main__":
    try:
        # Запускаем основную программу
        main()
        
    except KeyboardInterrupt:
        print("\n\nПрограмма прервана пользователем.")
    except Exception as e:
        print(f"\nПроизошла ошибка: {e}")
        print("Проверьте, что все необходимые библиотеки установлены:")
        print("- opencv-python")
        print("- numpy")
        print("- matplotlib")

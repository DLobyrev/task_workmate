import sys
import os
from reporter import PerformanceReporter

def main():
    # Проверка: достаточно ли аргументов
    if len(sys.argv) < 5:
        print("Использование: python main.py --report performance --files file1.csv [file2.csv ...]")
        sys.exit(1)

    # Проверка: правильные ли флаги
    if sys.argv[1] != '--report':
        print("Ошибка: первый аргумент должен быть --report")
        sys.exit(1)
    if sys.argv[2] != 'performance':
        print("Ошибка: поддерживается только отчёт 'performance'")
        sys.exit(1)
    if sys.argv[3] != '--files':
        print("Ошибка: третий аргумент должен быть --files")
        sys.exit(1)

    # Получаем список файлов
    file_paths = sys.argv[4:]
    if not file_paths:
        print("Ошибка: не указаны CSV-файлы")
        sys.exit(1)

    # Проверяем существование файлов
    for path in file_paths:
        if not os.path.isfile(path):
            print(f"Ошибка: файл не найден — {path}")
            sys.exit(1)

    # Загружаем и обрабатываем
    reporter = PerformanceReporter()
    for path in file_paths:
        reporter.load_from_file(path)

    report = reporter.generate_performance_report()
    PerformanceReporter.print_report(report)

if __name__ == "__main__":
    main()
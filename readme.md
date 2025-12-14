# Анализ эффективности разработчиков

Скрипт читает CSV-файлы с данными о сотрудниках и формирует отчёт `performance`:  
средняя эффективность по позициям, отсортированная по убыванию.

## Архитектура

Логика отчётов вынесена в класс `PerformanceReporter`. Чтобы добавить новый отчёт, достаточно создать новый метод  
(например, `generate_skills_report`) в этом классе и вызывать его при нужном значении аргумента `--report`.

## Запуск скрипта и тестов

```bash
python main.py --report performance --files employees1.csv employees2.csv
pip install -r requirements.txt
python -m pytest tests/
python -m pytest --cov=reporter tests/
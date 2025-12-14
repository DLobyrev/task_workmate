import pytest
import tempfile
import os
from reporter import PerformanceReporter


def test_generate_performance_report():
    """Тест расчёта средней эффективности по позициям."""
    reporter = PerformanceReporter()
    reporter.data = [
        {'name': 'A', 'position': 'Backend', 'performance': 4.8},
        {'name': 'B', 'position': 'Backend', 'performance': 4.6},
        {'name': 'C', 'position': 'Frontend', 'performance': 4.7},
    ]
    report = reporter.generate_performance_report()
    assert len(report) == 2
    assert report[0]['position'] == 'Backend'
    assert report[0]['performance'] == 4.70


def test_load_from_file():
    """Тест чтения CSV-файла."""
    content = """name,position,completed_tasks,performance,skills,team,experience_years
Alex,Backend,45,4.8,Python,API,5
Maria,Frontend,38,4.7,React,Web,4"""

    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.csv') as f:
        f.write(content)
        path = f.name

    try:
        reporter = PerformanceReporter()
        reporter.load_from_file(path)
        assert len(reporter.data) == 2
        assert reporter.data[0]['name'] == 'Alex'
        assert isinstance(reporter.data[0]['performance'], float)
    finally:
        os.unlink(path)
import csv

class PerformanceReporter:
    def __init__(self):
        self.data = []

    def load_from_file(self, filepath):
        with open(filepath, 'r', encoding='utf-8', newline='') as f:
            reader = csv.DictReader(f)
            for row in reader:
                row['performance'] = float(row['performance'])
                self.data.append(row)

    def generate_performance_report(self):
        groups = {}
        for row in self.data:  # ← вот здесь было self. — теперь исправлено!
            pos = row['position']
            perf = row['performance']
            if pos not in groups:
                groups[pos] = []
            groups[pos].append(perf)

        report = []
        for position, perf_list in groups.items():
            avg = sum(perf_list) / len(perf_list)
            report.append({
                'position': position,
                'performance': round(avg, 2)
            })

        report.sort(key=lambda x: x['performance'], reverse=True)
        return report

    @staticmethod
    def print_report(report_data):
        print("position".ljust(30) + "performance")
        print("-" * 45)
        for item in report_data:  # ← здесь было report_ — теперь исправлено!
            print(item['position'].ljust(30) + f"{item['performance']:.2f}")
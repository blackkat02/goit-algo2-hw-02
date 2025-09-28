from typing import List, Dict
from dataclasses import dataclass, field

@dataclass
class PrintJob:
    id: str
    volume: float
    priority: int
    print_time: int

@dataclass
class PrinterConstraints:
    max_volume: float
    max_items: int

def optimize_printing(print_jobs: List[Dict], constraints: Dict) -> Dict:
    """
    Оптимізує чергу 3D-друку за ієрархічною жадібною стратегією:
    1. Пріоритет (зростання).
    2. Об'єм (зростання).
    
    Args:
        print_jobs: Список завдань на друк (Dict).
        constraints: Обмеження принтера (Dict).

    Returns:
        Dict з порядком друку та загальним часом.
    """
    
    if not print_jobs:
        return {"print_order": [], "total_time": 0}

    jobs: List[PrintJob] = [PrintJob(**job_dict) for job_dict in print_jobs]
    printer_constraints = PrinterConstraints(**constraints)
    
    if printer_constraints.max_volume <= 0 or printer_constraints.max_items <= 0:
        return {"print_order": [], "total_time": 0}
        
    sorted_jobs = sorted(jobs, key=lambda job: (job.priority, job.volume))

    current_volume = 0.0
    current_items = 0
    total_time = 0
    print_order = []
    
    for job in sorted_jobs:
        volume_check = (current_volume + job.volume) <= printer_constraints.max_volume
        items_check = (current_items + 1) <= printer_constraints.max_items
        
        if volume_check and items_check:
            print_order.append(job.id)

            current_volume += job.volume
            current_items += 1
            total_time += job.print_time

    return {
        "print_order": print_order,
        "total_time": total_time
    }

# --- Тестування та Вивід ---

def test_printing_optimization():
    test1_jobs = [
        {"id": "M1", "volume": 100, "priority": 1, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 1, "print_time": 150}
    ]
    test2_jobs = [
        {"id": "M1", "volume": 100, "priority": 2, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 3, "print_time": 150}
    ]
    test3_jobs = [
        {"id": "M1", "volume": 250, "priority": 1, "print_time": 180},
        {"id": "M2", "volume": 200, "priority": 1, "print_time": 150},
        {"id": "M3", "volume": 180, "priority": 2, "print_time": 120}
    ]

    constraints = {
        "max_volume": 300,
        "max_items": 2
    }

    print("Тест 1 (однаковий пріоритет):")
    result1 = optimize_printing(test1_jobs, constraints)
    print(f"Порядок друку: {result1['print_order']}")
    print(f"Загальний час: {result1['total_time']} хвилин")

    print("\nТест 2 (різні пріоритети):")
    result2 = optimize_printing(test2_jobs, constraints)
    print(f"Порядок друку: {result2['print_order']}")
    print(f"Загальний час: {result2['total_time']} хвилин")

    print("\nТест 3 (перевищення обмежень):")
    result3 = optimize_printing(test3_jobs, constraints)
    print(f"Порядок друку: {result3['print_order']}")
    print(f"Загальний час: {result3['total_time']} хвилин")


if __name__ == "__main__":
    test_printing_optimization()


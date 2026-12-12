from math import ceil  # округляет число вверх до ближайшего целого.

# исходные данные (базовый вариант).
BASE_DATA = {
    "workers": 42,  # число работников
    "shifts": 2,  # сменность
    "hours_per_shift": 8,        # продолжительность смены
    "reg_days": 247,             # рабочих дней в году
    "machines": 18,              # кол-во станков
    "power_kw": 540,             # мощность в киловаттах
    "price_machine": 4_800_000,  # средняя цена станка
    "plan_parts": 120_000,       # план выпуска деталей в год
    "norm_time": 0.42,           # норма времени на изготовление одной детали
    "hourly_rate": 420,          # ставка в час
    "premia": 0.25,              # премия, доля от тарифа
    "overhead": 1.8,             # накладные расходы, доля от прямой зарплаты
    "material_per_part": 86,     # материалы на одну деталь
    "energy_price": 7.9,         # цена (расходы) на электроэнергию
    "load_factor": 0.72,         # доля загрузки станков
}

# Вариант 5: исходные параметры + изменённые данные в варианте.
VARIANT_5_DATA = {
    **BASE_DATA,
    "workers": 48,
    "shifts": 3,
    "machines": 22,
    "plan_parts": 170_000,
    "norm_time": 0.36,
    "hourly_rate": 480,
    "energy_price": 9.4,
}

WORKER_TIME_FACTOR = 0.9       # коэффициент невыходов работников на смену
REPAIR_LOSS_RATE = 0.05        # потери на ремонт и переналадку (5%)
NORM_FULFILMENT_FACTOR = 1.0   # коэффициент выполнения норм (в 5 пункте задания)
CONTRIBUTION_RATE = 0.302      # отчисления от фонда оплаты труда, доля
WHOLESALE_PRICE = 218          # оптовая цена одной детали за штуку

# Таблица отчёта, чуть ниже будет определена функция calculate_indicators, для расчёта каждого показателя производства
REPORT_ROWS = [
    ("Номинальный фонд рабочего, ч/год", "nominal_worker_hours", 0),
    ("Полезный фонд рабочего, ч/год", "useful_worker_hours", 0),
    ("Действительный фонд станка, ч/год", "machine_hours", 0),
    ("Трудоёмкость программы, нормо-ч", "labor_hours", 0),
    ("Выработка, дет./чел.", "parts_per_worker", 0),
    ("Выработка, нормо-ч/чел.", "labor_hours_per_worker", 2),
    ("Расчётная численность, чел.", "required_workers", 1),
    ("Расчётное число станков, шт.", "required_machines", 2),
    ("Коэффициент загрузки оборудования", "equipment_utilization", 3),
    ("Коэффициент сменности (режим / по станко-часам)", "shift_ratio", None),
    ("Производственная мощность, дет./год", "capacity", 0),
    ("Резерв мощности, дет./год", "capacity_reserve", 0),
    ("Полная себестоимость, руб.", "total_cost", 0),
    ("Себестоимость детали, руб.", "cost_per_part", 2),
    ("Фондоотдача, руб./руб.", "asset_turnover", 3),
]

# большая функция для расчёта всех показателей производства
def calculate_indicators(data):
    # часто используемые параметры:
    workers = data["workers"]
    shifts = data["shifts"]
    machines = data["machines"]
    plan_parts = data["plan_parts"]
    norm_time = data["norm_time"]
    # расчитываемые параметры для отчёта:
    nominal_worker_hours = data["reg_days"] * data["hours_per_shift"]  # номинальный фонд рабочего
    useful_worker_hours = nominal_worker_hours * WORKER_TIME_FACTOR  # полезный фонд рабочего
    one_shift_machine_hours = nominal_worker_hours * (1 - REPAIR_LOSS_RATE)  # действительный фонд времени станка
    machine_hours = one_shift_machine_hours * shifts  # действительный годоваой фонд станка с учётом сменности

    labor_hours = plan_parts * norm_time  # трудоёмкость годовой программы, норма-часы
    machine_hours_needed = labor_hours  # необходимое время работы станков, станко-часы
    required_workers = labor_hours / (useful_worker_hours * NORM_FULFILMENT_FACTOR)  # расчётная численность работчих
    required_machines = machine_hours_needed / machine_hours  # расчётное кол-во станков
    shift_ratio_by_hours = machine_hours_needed / (machines * one_shift_machine_hours)  # коэффициент сменности по станко-часам

    capacity = machines * machine_hours / norm_time  # производственная мощность цеха (деталей в год)
    capacity_reserve = capacity - plan_parts  # резерв производственной мощности (тоже деталей в год)

    direct_wages = labor_hours * data["hourly_rate"]  # прямая зарплата
    bonus = direct_wages * data["premia"]  # премия работников
    payroll = direct_wages + bonus  # фонд оплаты труда
    contributions = payroll * CONTRIBUTION_RATE  # отчисления из фонда оплаты труда
    materials_cost = plan_parts * data["material_per_part"]  # затраты на материал для годовой программы

    # Электроэнергия рассчитывается по формуле из пункта 10 задания:
    energy_cost = (
        data["power_kw"] * machine_hours * data["load_factor"]
        * machines * data["energy_price"]
    )
    
    overhead_cost = payroll * data["overhead"]  # накладные расходы
    total_cost = payroll + contributions + materials_cost + energy_cost + overhead_cost  # полная себестоимость годовой программы

    output_value = plan_parts * WHOLESALE_PRICE  # стоимость годового выпуска деталей в рублях
    equipment_value = machines * data["price_machine"]  # общая стоимость установленного оборудования

    return {  # возвращаем все посчитанные характеристики
        "nominal_worker_hours": nominal_worker_hours,
        "useful_worker_hours": useful_worker_hours,
        "machine_hours": machine_hours,
        "labor_hours": labor_hours,
        "parts_per_worker": plan_parts / workers,
        "labor_hours_per_worker": labor_hours / workers,
        "required_workers": required_workers,
        "required_machines": required_machines,
        "equipment_utilization": required_machines / machines,
        "shift_ratio": (shifts, shift_ratio_by_hours),
        "capacity": capacity,
        "capacity_reserve": capacity_reserve,
        "total_cost": total_cost,
        "cost_per_part": total_cost / plan_parts,
        "asset_turnover": output_value / equipment_value,
    }

# нужно проверить, хватает ли рабочих в штате для выполнения плана (пункт 5 задания)
def print_staffing(label, actual_workers, required_workers):
    """label -- название варианта
    actual_workers -- сколько рабочих есть в цехе.
    required_workers -- расчётное кол-во рабочих"""
    minimum_workers = ceil(required_workers)
    status = "штата достаточно" if actual_workers >= minimum_workers else "штата недостаточно"
    print(f"{label}. В штате {actual_workers} чел., требуется минимум {minimum_workers} чел. — {status}.")


def format_value(value, decimals):
    """функция получает значение и возвращает его в строку,
    которую выводим в итоговой таблице
    value -- значение для вывода
    decimals -- кол-во знаков после запятой"""
    if decimals is None:
        scheduled, by_hours = value
        return f"{scheduled} / {by_hours:.2f}"  # сменность по режиму / сменность по станко-часам
    return f"{value:,.{decimals}f}".replace(",", " ")


def print_report(base, variant) -> str:
    """Вывод итоговой таблицы
    с базовым вариантом и вариантом 5.
    base -- результаты базового варианта
    variant -- результаты варианта 5"""  # ниже в общей функции всё расчитали
    print(f"{'Показатель':<48} | {'База':>14} | {'Вариант 5':>14}")  # заголовок таблицы
    print("-" * 48 + "-+-" + "-" * 14 + "-+-" + "-" * 14)  # линия разграничения таблицы
    # циклом по показателю, ключам в словарях результатов, decimals -- знаки после запятой
    for label, key, decimals in REPORT_ROWS:
        base_value = format_value(base[key], decimals)  # записываем в базу
        variant_value = format_value(variant[key], decimals)  # записываем в вариант 5
        print(f"{label:<48} | {base_value:>14} | {variant_value:>14}")


def main():  # основная функция, где собираем всё вместе
    base = calculate_indicators(BASE_DATA)
    variant = calculate_indicators(VARIANT_5_DATA)

    print_staffing("Базовый вариант", BASE_DATA["workers"], base["required_workers"])
    print_staffing("Вариант 5", VARIANT_5_DATA["workers"], variant["required_workers"])
    print("Сменность по станко-часам показывает, сколько смен нужно для выполнения плана.")
    print()
    print_report(base, variant)


if __name__ == "__main__":
    main()

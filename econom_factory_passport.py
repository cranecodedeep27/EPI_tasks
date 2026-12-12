# Экономический паспорт завода.

from dataclasses import dataclass
from math import ceil


# Исходные данные. Денежные величины указаны в тыс. руб.
# Каждая строка содержит наименование, выпуск в штуках и цену за штуку.
PRODUCTS = (
    ("A", 12_000, 45),
    ("Б", 8_000, 62),
    ("В", 5_000, 88)
)
WIP_START = 1_800              # незавершёнка на начало года /
WIP_END = 2_100                # на конец года.
MATERIAL_COST = 610_000        # материальные затраты.
MACHINE_HOURS = 4_000          # годовой фонд времени станка.
MACHINE_COUNT = 46             # количество станков
NORM_FULFILMENT = 1.12         # коэффициент выполнения норм.
PROGRAM_LABOR_HOURS = 178_000  # трудоёмкость программы.
TURNOVER_YEAR_DAYS = 360       # длительность оборота (дней).
FIXED_COST_SHARE = 0.40        # точка безубыточности


@dataclass(frozen=True)
class Variant:
    fixed_assets: int     # среднегодовая стоимость ОПФ (в тыс. руб.)
    working_capital: int  # оборотные средства (тыс. руб.)
    staff: int            # численность ППП (чел.)
    total_cost: int       # полная себестоимость выпуска (тыс. руб.)
    
    
VARIANTS = {
    1: Variant(fixed_assets=96_000, working_capital=28_400,
               staff=320, total_cost=1_040_000),
    2: Variant(fixed_assets=102_000, working_capital=31_500,
               staff=340, total_cost=1_090_000),
    3: Variant(fixed_assets=102_000, working_capital=25_900,
               staff=295, total_cost=985_000)
}


def calculate(variant):
    '''Вернуть 12 показателей и промежуточные значения для отчёта.'''
    product_values = {
        name: quantity * price for name, quantity, price in PRODUCTS
    }
    units = sum(quantity for _, quantity, _ in PRODUCTS)

    # 1-2. Товарная и валовая продукция.
    sales = sum(product_values.values())
    gross_output = sales + (WIP_END - WIP_START)

    # 3-5. Показатели использования основных фондов и оборудования.
    asset_turnover = sales / variant.fixed_assets
    asset_intensity = variant.fixed_assets / sales
    assets_per_worker = variant.fixed_assets / variant.staff
    machine_capacity = MACHINE_COUNT * MACHINE_HOURS * NORM_FULFILMENT
    machine_load = PROGRAM_LABOR_HOURS / machine_capacity

    # 6–8. Оборачиваемость, производительность и материалоёмкость.
    working_capital_turnover = sales / variant.working_capital
    turnover_days = TURNOVER_YEAR_DAYS / working_capital_turnover
    labor_productivity = sales / variant.staff
    material_intensity = MATERIAL_COST / sales

    # 9–11. Прибыль, рентабельность и затраты на рубль выпуска.
    profit = sales - variant.total_cost
    product_profitability = profit / variant.total_cost * 100
    fund_profitability = profit / (variant.fixed_assets + variant.working_capital) * 100
    cost_per_ruble = variant.total_cost / sales
    
    # 12. ТБУ при сохранении структуры выпуска А, Б и В.
    fixed_cost = variant.total_cost * FIXED_COST_SHARE
    variable_cost = variant.total_cost - fixed_cost
    average_price = sales / units
    # Общие переменные затраты распределяем пропорционально выручке
    # изделий. Тогда переменные затраты на штуку пропорциональны её цене.
    variable_cost_share = variable_cost / sales
    average_variable_cost = sum(
        quantity * (price * variable_cost_share)
        for _, quantity, price in PRODUCTS
    ) / units
    unit_margin = average_price - average_variable_cost
    break_even = fixed_cost / unit_margin if unit_margin > 0 else None

    return {
                "product_values": product_values,
        "units": units,
        "sales": sales,
        "gross_output": gross_output,
        "asset_turnover": asset_turnover,
        "asset_intensity": asset_intensity,
        "assets_per_worker": assets_per_worker,
        "machine_load": machine_load,
        "working_capital_turnover": working_capital_turnover,
        "turnover_days": turnover_days,
        "labor_productivity": labor_productivity,
        "material_intensity": material_intensity,
        "profit": profit,
        "product_profitability": product_profitability,
        "fund_profitability": fund_profitability,
        "cost_per_ruble": cost_per_ruble,
        "fixed_cost": fixed_cost,
        "average_price": average_price,
        "average_variable_cost": average_variable_cost,
        "break_even": break_even,
    }
    

def format_number(value, decimals=2):
    return f"{value:,.{decimals}f}".replace(",", " ").replace(".", ",")


def print_report(number, result):
    print(f"\nВариант {number}")
    print("1.  Товарная продукция")
    for name, value in result["product_values"].items():
        print(f"    {name} — {format_number(value, 0)} тыс. ₽")
    print(f"    Итого — {format_number(result['sales'], 0)} тыс. ₽")
    print(f"2.  Валовая продукция — {format_number(result['gross_output'], 0)} тыс. ₽")
    print(f"3.  Фондоотдача — {format_number(result['asset_turnover'])} ₽/₽")
    print(f"    Фондоёмкость — {format_number(result['asset_intensity'], 4)} ₽/₽")
    print(f"4.  Фондовооружённость — {format_number(result['assets_per_worker'])} тыс. ₽/чел.")

    machine_load = result["machine_load"]
    capacity_status = "парк справляется" if machine_load <= 1 else "парк — узкое место"
    print(f"5.  Коэффициент интенсивной загрузки — {format_number(machine_load, 4)}")
    print(f"    Загрузка {format_number(machine_load * 100)} % — {capacity_status}.")

    print(f"6.  Коэффициент оборачиваемости — {format_number(result['working_capital_turnover'])}")
    print(f"    Длительность оборота — {format_number(result['turnover_days'])} дн.")
    print(f"7.  Производительность труда — {format_number(result['labor_productivity'])} тыс. ₽/чел.")
    print(f"8.  Материалоёмкость — {format_number(result['material_intensity'], 4)} ₽/₽")
    print(f"9.  Прибыль от реализации — {format_number(result['profit'], 0)} тыс. ₽")
    print(f"10. Рентабельность продукции — {format_number(result['product_profitability'])} %")
    print(f"    Рентабельность фондов — {format_number(result['fund_profitability'])} %")
    print(f"11. Затраты на 1 ₽ товарной продукции — {format_number(result['cost_per_ruble'], 4)} ₽")

    units = result["units"]
    break_even = result["break_even"]
    print("12. Точка безубыточности")
    print(f"    Постоянные затраты — {format_number(result['fixed_cost'], 0)} тыс. ₽")
    print(f"    Средняя цена — {format_number(result['average_price'])} тыс. ₽/шт.")
    print(f"    Средние переменные затраты — {format_number(result['average_variable_cost'])} тыс. ₽/шт.")
    print(f"    Выпуск по условию — {format_number(units, 0)} шт.")
    if break_even is None:
        print("    ТБУ недостижима при неположительном маржинальном доходе на штуку.")
    else:
        print(f"    Расчётная ТБУ — {format_number(break_even)} шт.")
        print(f"    Минимальный целый выпуск по модели — {format_number(ceil(break_even), 0)} шт.")
        if units > break_even:
            print("    Выпуск выше ТБУ.")
        elif units < break_even:
            print("    Выпуск ниже ТБУ.")
        else:
            print("    Выпуск равен ТБУ.")

    financial_result = "прибылен" if result["profit"] > 0 else (
        "убыточен" if result["profit"] < 0 else "работает без прибыли и убытка"
    )
    print(f"Вывод. Станочный {capacity_status}, плановый выпуск {financial_result}.")
    print("Для проверки достаточности ППП нужен фонд рабочего времени одного сотрудника.")
    print("Для проверки оборотных средств нужен норматив или расчётная потребность в них.")



if __name__ == "__main__":
    for variant_number, variant in VARIANTS.items():
        print_report(variant_number, calculate(variant))
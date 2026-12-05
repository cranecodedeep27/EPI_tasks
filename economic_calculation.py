from math import ceil
from sys import argv


# Общие исходные данные за квартал
F = 9_600_000
OPF = 54_000_000
CH = 46
OS = 6_200_000
TAX_RATE = 0.20
DAYS = 90


def calculate_indicators(V, variable_costs, margin, price):
    """Расчёт десяти экономических показателей."""
    # 2. Полная себестоимость и доли затрат
    C = variable_costs + F
    variable_share = variable_costs / C * 100
    fixed_share = F / C * 100

    # 3. Прибыль от продаж
    P = V - C

    # 4. Рентабельность
    sales_profitability = P / V * 100
    product_profitability = P / C * 100

    # 5. Точка безубыточности и запас финансовой прочности
    # Округляем вверх: количество изготовленных деталей должно быть целым.
    Qkr = ceil(F / margin)
    Vkr = price * Qkr
    safety_margin = V - Vkr
    safety_margin_percent = safety_margin / V * 100

    # 6. Фондоотдача и фондоёмкость
    FO = V / OPF
    FE = 1 / FO

    # 7. Выработка на рабочего, тыс. руб./чел.
    productivity = V / CH / 1000

    # 8. Оборачиваемость
    Kob = V / OS
    Dob = DAYS / Kob

    # 9. Чистая прибыль
    Pch = P * (1 - TAX_RATE)

    # 10. Рентабельность основных фондов
    OPF_profitability = Pch / OPF * 100

    # Контроль расчётов (не выводится на экран)
    assert isinstance(Qkr, int)
    assert Vkr == price * Qkr
    assert round(variable_share + fixed_share, 2) == 100
    assert round(FO * FE, 2) == 1
    assert Pch == P * 0.8

    return {
        'V': V,
        'C': C,
        'variable_share': variable_share,
        'fixed_share': fixed_share,
        'P': P,
        'sales_profitability': sales_profitability,
        'product_profitability': product_profitability,
        'Qkr': Qkr,
        'Vkr': Vkr,
        'safety_margin': safety_margin,
        'safety_margin_percent': safety_margin_percent,
        'FO': FO,
        'FE': FE,
        'productivity': productivity,
        'Kob': Kob,
        'Dob': Dob,
        'Pch': Pch,
        'OPF_profitability': OPF_profitability
    }


def print_indicators(r):
    """Вывод показателей."""
    rows = [
        ('1. Выручка', r['V'], 0, 'руб.'),
        ('2. Полная себестоимость', r['C'], 0, 'руб.'),
        ('2.1. Доля переменных затрат', r['variable_share'], 2, '%'),
        ('2.2. Доля постоянных затрат', r['fixed_share'], 2, '%'),
        ('3. Прибыль от продаж', r['P'], 0, 'руб.'),
        ('4.1. Рентабельность продаж', r['sales_profitability'], 2, '%'),
        ('4.2. Рентабельность продукции', r['product_profitability'], 2, '%'),
        ('5.1. Точка безубыточности', r['Qkr'], 0, 'шт.'),
        ('5.2. Точка безубыточности', r['Vkr'], 0, 'руб.'),
        ('5.3. Запас финансовой прочности', r['safety_margin'], 0, 'руб.'),
        ('5.4. Запас финансовой прочности', r['safety_margin_percent'], 2, '%'),
        ('6.1. Фондоотдача', r['FO'], 2, 'руб./руб.'),
        ('6.2. Фондоёмкость', r['FE'], 2, 'руб./руб.'),
        ('7. Выработка на рабочего', r['productivity'], 2, 'тыс. руб./чел.'),
        ('8.1. Коэффициент оборачиваемости', r['Kob'], 2, 'об./квартал'),
        ('8.2. Длительность оборота', r['Dob'], 2, 'дн.'),
        ('9. Чистая прибыль', r['Pch'], 0, 'руб.'),
        ('10. Рентабельность ОПФ', r['OPF_profitability'], 2, '%')
    ]

    for name, value, precision, unit in rows:
        print(f'{name:<38} {value:>12.{precision}f} {unit}')


def one_product():
    """Основное задание: одна деталь."""
    p = 48_000
    Q = 1200
    v = 31_000

    # 1. Выручка и переменные затраты
    V = p * Q
    variable_costs = v * Q
    margin = p - v

    # При заданных исходных данных Qkr = 565, а не 800.
    # Поэтому контроль Qkr == 800 из образца невозможен.
    result = calculate_indicators(V, variable_costs, margin, p)
    print_indicators(result)


def two_products():
    """Дополнительное задание: две детали."""
    # Вал-шестерня
    Q1, p1, v1 = 1200, 48_000, 31_000

    # Фланец
    Q2, p2, v2 = 800, 22_000, 14_000

    # Маржинальная прибыль по каждому изделию
    w1 = (p1 - v1) * Q1
    w2 = (p2 - v2) * Q2

    share1 = w1 / (w1 + w2)
    share2 = w2 / (w1 + w2)

    # Распределение постоянных затрат
    F1 = F * share1
    F2 = F * share2

    # Полная себестоимость каждого изделия
    C1 = v1 * Q1 + F1
    C2 = v2 * Q2 + F2

    # Общая выручка и общие переменные затраты
    V = p1 * Q1 + p2 * Q2
    variable_costs = v1 * Q1 + v2 * Q2

    # Средневзвешенная маржа по формуле преподавателя
    weighted_margin = (p1 - v1) * share1 + (p2 - v2) * share2

    # Для денежной точки безубыточности применяем те же веса.
    weighted_price = p1 * share1 + p2 * share2

    result = calculate_indicators(
        V, variable_costs, weighted_margin, weighted_price
    )

    assert round(F1 + F2, 2) == F
    assert round(C1 + C2, 2) == result['C']

    print_indicators(result)

    print()
    print(f'Постоянные затраты вал-шестерни: {F1:.2f} руб.')
    print(f'Постоянные затраты фланца: {F2:.2f} руб.')
    print(f'Себестоимость вал-шестерни: {C1:.2f} руб.')
    print(f'Себестоимость фланца: {C2:.2f} руб.')
    print(f'Средневзвешенная маржа на единицу: {weighted_margin:.2f} руб.')


if __name__ == '__main__':
    # Обычный запуск — основное задание.
    # python economic_calculation.py --extra — дополнительное задание.
    if '--extra' in argv:
        two_products()
    else:
        one_product()

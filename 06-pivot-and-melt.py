import pandas as pd

df = pd.DataFrame([
    (601, "Москва", "10.01.2026", "delivered", 1200),
    (602, "Москва", "14.01.2026", "delivered", 2300),
    (603, "Казань", "17.01.2026", "delivered", 900),
    (604, "Пермь", "20.01.2026", "cancelled", 4000),
    (605, "Москва", "03.02.2026", "delivered", 3100),
    (606, "Пермь", "06.02.2026", "delivered", 1700),
    (607, "Казань", "09.02.2026", "pending", 2200),
    (608, "Казань", "31.02.2026", "delivered", 800),
    (609, "Пермь", "15.02.2026", "delivered", 1300),
    (610, "Москва", "20.02.2026", "pending", 4200),
    (611, "Казань", "24.01.2026", "delivered", 1100),
], columns=["order_id", "city", "date_text", "status", "amount"])

plans = pd.DataFrame([
    ("Москва", 3400, 3500),
    ("Казань", 2000, 1500),
    ("Пермь", 1000, 2800),
], columns=["city", "2026-01", "2026-02"])

df['date_text'] = pd.to_datetime(df['date_text'], format='%d.%m.%Y', errors='coerce')
df= df.rename(columns={'date_text':'date'}) # Переименновываем колонки
df = df[(df['status'] == 'delivered') & (df['date'].notna())]
df['month'] = df['date'].dt.strftime('%Y-%m') # Вытаскиваем из даты год и месясц
actual_wide = df.pivot_table(
    index='city',
    columns='month',
    values='amount',
    aggfunc='sum',
    fill_value=0
) # Широкая таблица с агрегацией. Города должны стать строками, месяцы — столбцами, а в ячейках должна быть сумма amount

plans = plans.melt(
    id_vars='city', # Колонка, которая остаётся на месте
    value_vars=["2026-01", "2026-02"], # Какие колонки свернуть в строки/назания каких колонок запизать в одну колонку
    var_name='month', # Название для колонки с названиями колонок исходной таблицы
    value_name='plan' # Название для колонки со значениями исходных колонок, которые были свёрнуты 
)
actual_wide = actual_wide.reset_index().melt( # city в индексе, поэтому сбрасываем их
    id_vars='city', # Колонка, которая остаётся на месте
    value_vars=["2026-01", "2026-02"], # Какие колонки свернуть в строки/назания каких колонок запизать в одну колонку
    var_name='month', # Название для колонки с названиями колонок исходной таблицы
    value_name='plan' # Название для колонки со значениями исходных колонок, которые были свёрнуты 
)
mer = pd.merge(
    actual_wide,
    plans,
    on=['city', 'month'], # По каким колонкам связываем
    how='outer'
)
mer = mer.rename(columns={'plan_x':'actual',
                          'plan_y':'plan'})
mer['delta'] = mer['actual'] - mer['plan']

mer.set_index(['city', 'month'], inplace=True) # Мультииндекс
mer = mer.sort_index() # Сортировка мультииндекса
print(mer.loc['Москва']) # Данные по внешнему уровню индекса
print(mer.loc[('Москва', '2026-02'), 'delta']) # Данные на пересечении индексов + из конкретной колонки
print(mer.xs('2026-02', level='month')) # Значения из конкретного индекса внутреннего уровня
mers = mer[mer['delta'] < 0].sort_values(by='delta')
print(mers.index)

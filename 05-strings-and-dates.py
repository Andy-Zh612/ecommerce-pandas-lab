import pandas as pd

df = pd.DataFrame([
    (501, " Москва ", "30.01.2026", "vip+ курьер", 1200),
    (502, "МОСКВА", "31.01.2026", "vip курьер", 2000),
    (503, "москва", "01.02.2026", "VIP+ самовывоз", 3400),
    (504, "Казань ", "02.02.2026", None, 1500),
    (505, " казань", "03.02.2026", "vip++", 2800),
    (506, "КАЗАНЬ", "31.02.2026", "vip+ курьер", 4500),
    (507, "Пермь", None, "промо", 900),
    (508, " ПЕРМЬ ", "28.02.2026", "VIP+", 1100),
    (509, "пермь", "01.03.2026", "скидка", 1900),
    (510, "Пермь ", "02.03.2026", "промо", 2600),
], columns=["order_id", "city", "date_text", "note", "amount"])
# print(len(set(df['city'].tolist()))) # Переводим колонку в список, потом в множество и считаем количество уникальных значений
df['city_clean'] = df['city'].str.strip().str.lower()
# print(df['city_clean'].nunique()) # Подсчёт уникальных значений
df['is_vip_plus'] = df['note'].str.contains(r'vip\+', case=False) 
# ИЛИ df['is_vip_plus'] = df['note'].str.contains('vip+', case=False, regex=False)
dff = df[df['is_vip_plus'] == True]
# print(dff['order_id'])

df['order_date'] = pd.to_datetime(df['date_text'], format="%d.%m.%Y", errors='coerce') # Переводим текст в дату, явно задаём формат «день.месяц.год» и обрабатываем ошибки
dff = df[df['order_date'].isna()] # Маска для пустых значений
# print(dff[['order_id', 'date_text']])
dff = df[~df['order_date'].isna()] # Оьратное условие
dff['dow'] = dff['order_date'].dt.dayofweek # Получаем номер дня недели из даты, начиная с 0
dfss = dff[dff["dow"].isin([5, 6])] # Суббота и воскресенье
# print(dfss['order_id'])

monthly = dff.resample("MS", on="order_date").agg(
    orders_count=("order_id", "count"),
    revenue=("amount", "sum")
) # resample группирует по датам. Применил агрегацию, собрал новую таблицу
print(monthly)

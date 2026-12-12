from io import StringIO
import pandas as pd
csv_text = """order_id;city;status;amount;delivery_days
301;Москва;delivered;5000;2
302;Казань;delivered;3000;3
303;Пермь;delivered;4000;5
304;Москва;delivered;7000;
305;Казань;cancelled;6000;
306;Пермь;delivered;5500;4
307;Москва;delivered;8000;4
308;Казань;delivered;7000;5
309;Пермь;processing;9000;
310;Москва;cancelled;15000;
311;Казань;delivered;2000;
312;Пермь;delivered;500;6
"""
df = pd.read_csv(StringIO(csv_text), sep=";")

delivered = df[df['status'] == 'delivered']
d = delivered.groupby('city', as_index=False).agg(orders_count=('status', 'count'), known_days=('delivery_days', 'count'),
                                  revenue=('amount', 'sum'), avg_days=('delivery_days', 'mean')) # Группируем по городу, не 
# делая его индексом, создаём колонки на основе колонок из другой таблицы
d = d.sort_values(by='revenue', ascending=False) # Сортировка по выручке по убыванию

delivered['city_revenue'] = delivered.groupby('city')['amount'].transform('sum') # Новая колонка; группировка по городам, считаем
# сумму выручки для каждого города и растягиваем на всю таблицу
delivered['revenue_share'] = delivered['amount']/delivered['city_revenue']
# print(delivered.groupby('city')['revenue_share'].agg('sum')) # Проверка: сумма revenue_share в каждом городе равна 1

dd = delivered.groupby('city').filter(lambda x: x['amount'].sum() >= 12000)
print(dd[['city', 'order_id']])

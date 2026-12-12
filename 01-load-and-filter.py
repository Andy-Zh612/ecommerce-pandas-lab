from io import StringIO
import pandas as pd

csv_text = """order_id;city;status;amount;delivery_days
104;Москва;delivered;1500;3
108;Казань;delivered;5000;5
115;Москва;cancelled;2200;
121;Пермь;delivered;3300;4
126;Казань;delivered;1499;4
130;Москва;delivered;5001;5
137;Казань;processing;2700;
142;Москва;delivered;3100;
148;Пермь;delivered;2800;
154;Казань;delivered;4100;6
160;Москва;delivered;39000;7
167;Пермь;processing;1800;
"""
source = StringIO(csv_text) # StringIO(csv_text) превращает текст в поток, который pandas может читать как файл.

# ==========1==========
first = pd.read_csv(source, sep=';', index_col='order_id')
# print(first.shape)
# print(first.head(3))
# for x in first.columns:
#     # print(f'{x} - {int(first.shape[0]-first[x].describe(include='object')['count'])}')
#     print(first[x].isna())
# print(first['amount'].describe()) # Стоит проверить заказ 160 - слишком большое значение, больше трёх стандартных отклонений от среднего
# top = first['city'].describe(include='object')['top']
# print(first[first['city'] == top].count())

# ==========2==========
dff = first[first['city'].isin(['Москва', 'Казань']) & first['amount'].between(1500, 5000) & (first['status'] == "delivered")]
df = dff[['city', 'amount', 'delivery_days']]
print(df) 
is_late = first[((first["delivery_days"].isna()) | (first["delivery_days"] > 5)) & (first['city'].isin(['Москва', 'Казань']))]
# is_missing = first[(first["delivery_days"].isna()) & (first['city'].isin(['Москва', 'Казань']))]
print(is_late)
# print(is_missing)

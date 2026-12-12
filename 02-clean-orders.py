from io import StringIO

import pandas as pd

csv_text = """order_id;status;unit_price;qty;discount_pct;note
208;shipped;4500;2;;fragile
201;paid;2500;2;10;
211;paid;6000;2;0;pickup
203;paid;10000;1;10;
205;shipped;4000;2;;gift
206;paid;;2;5;
207;shipped;2200;;0;
210;shipped;1500;3;0;
212;cancelled;15000;1;0;refund
214;shipped;5000;0;0;
213;paid;2000;3;;pickup
209;pending;7000;2;0;
"""

df = pd.read_csv(StringIO(csv_text), sep=";")
print(df.isna().sum()) # Сумма пропусков в каждом столбце
df_cln = df.dropna(subset=['unit_price', 'qty'])
num = df.loc[~df['order_id'].isin(df_cln['order_id']), 'order_id'].tolist() # Номера тех, которые удалил
df = df.dropna(subset=['unit_price', 'qty']) # Удалил строки, где в 'unit_price', 'qty' пропуски 
df['discount_pct'] = df['discount_pct'].fillna(0) # Заполнить пропуски значением
df.rename(columns={"qty": "quantity"}, inplace=True) # Переименовать конкретный столбец
df['quantity'] = df['quantity'].astype(int) # Поменять тип данных столбца
df = df.drop(columns=['note']) # Удалить колонку
df = df[(df['status'].isin(['paid', 'shipped'])) & (df['quantity'] > 0)]
df['total'] = round(df['unit_price'] * df['quantity'] * (1 - df['discount_pct'] / 100), 2) # Новая колонка, заполненная на основе значений из ругих колонок

df = df.sort_values(by=['total', 'order_id'], ascending=[False, True]) # Сортировка total по убыванию и order_id по возрастанию
df['rank_dense'] = df['total'].rank(ascending=False, method='dense') # При равных метах не пропускает следующие места
df['rank_min'] = df['total'].rank(ascending=False, method='min') # При равных метах пропускает следующие места
df_r = df[['order_id', 'total', 'rank_dense', 'rank_min']]
print(df_r)
df_rd = df_r[df_r['rank_dense'] <= 3]
df_rm = df_r[df_r['rank_min'] <= 3]
print(df_rd)
print(df_rm)

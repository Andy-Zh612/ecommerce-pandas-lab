import pandas as pd

order_cols = ["order_id", "customer_id", "city", "delivery_type", "amount"]
orders_mon = pd.DataFrame([
    (401, 1, "Москва", "standard", 2500),
    (402, 2, "Казань", "express", 3200),
    (403, 1, "Москва", "express", 4100),
    (404, 99, "Пермь", "standard", 1800),
], columns=order_cols)
orders_tue = pd.DataFrame([
    (405, 3, "Пермь", "standard", 4900),
    (406, 2, "Казань", "standard", 2100),
    (407, 3, "Пермь", "express", 3500),
    (408, 1, "Москва", "standard", 1200),
], columns=order_cols)
orders = pd.concat([orders_mon, orders_tue], ignore_index=True) # Соединяем две таблицы по вертикали со сквозным индексом
# print(orders)

customers = pd.DataFrame([
    (1, "Анна"),
    (2, "Борис"),
    (3, "Вера"),
    (4, "Глеб"),
], columns=["customer_id", "name"])
# Соединяем две таблицы по общему столбцу
lor = orders.merge(customers, on='customer_id', how='left')
# print(lor)
ior = orders.merge(customers, on='customer_id', how='inner')
# print(ior)

tariffs = pd.DataFrame([
    ("Москва", "standard", 250),
    ("Москва", "express", 500),
    ("Казань", "standard", 200),
    ("Казань", "express", 450),
    ("Пермь", "standard", 220),
], columns=["city", "delivery_type", "fee"])
orders_ = orders.merge(tariffs, on=['city', 'delivery_type'], how='left')

orders['total_amount'] = orders.groupby('customer_id')['amount'].transform('sum') # Растягиваем по всей таблице общую сумму всех заказов для каждого клиента
# print(orders)
orders['total_amount'] = orders.groupby('customer_id')['amount'].agg('sum')
customers = customers.join(orders['total_amount'], on='customer_id').fillna(0)
print(customers)

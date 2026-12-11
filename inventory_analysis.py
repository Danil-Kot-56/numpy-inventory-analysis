import numpy as np

products = np.array([
    "Дубовый веник",
    "Берёзовый веник",
    "Полотенце",
    "Крем Мальвина",
    "Шапка для бани",
])

stock = np.array([12, 7, 15, 4, 10])
prices = np.array([350, 280, 500, np.nan, 400]) 

sales = np.array([
    [2, 5, 1, 0, 3],
    [4, 3, 2, 1, 2],
    [1, 2, 3, 0, 1],
    [3, 4, 2, 2, 0],
    [2, 6, 1, 1, 4],
    [5, 3, 4, 0, 2],
    [3, 5, 2, 1, 3],
])

mask = stock < 10
low_stock_products = products[mask]
print(f"Осталось меньше 10 единиц: {', '.join(low_stock_products)}")

values = stock * prices
print(f"Стоимость остатков по известным ценам: {np.nansum(values):.2f} ₽")

mask_prices = np.isnan(prices)
print(f"Товары с неизвестной ценой: {', '.join(products[mask_prices])}")

sales_by_day = np.sum(sales, axis=1)
print(f"Продажи по дням: {sales_by_day}")
sales_by_product = np.sum(sales, axis=0)
print(f"Продажи по товарам: {sales_by_product}")
sales_by_week = np.sum(sales_by_day)
print(f"Общие продажи за неделю: {sales_by_week}")

best_index = np.argmax(sales_by_product)
print(
    f"Самый продаваемый товар: {products[best_index]} — "
    f"{sales_by_product[best_index]} шт."
)
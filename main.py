def convert_currency(amount, from_cur, to_cur):
    rates = {"USD": 1.0, "EUR": 0.92, "RUB": 92.5}
    if from_cur not in rates or to_cur not in rates:
        raise ValueError("Неизвестная валюта")
    return round(amount / rates[from_cur] * rates[to_cur], 2)

print("=== Конвертер валют ===")
print("100 USD -> EUR:", convert_currency(100, "USD", "EUR"), "EUR")
print("100 USD -> RUB:", convert_currency(100, "USD", "RUB"), "RUB")
print("100 EUR -> USD:", convert_currency(100, "EUR", "USD"), "USD")
print("\n--- Проверка обработки ошибок ---")
try:
    convert_currency(100, "USD", "ABC")
except ValueError as e:
    print("Ошибка:", e)

input("\nНажмите Enter для выхода...")

# Лабораторна робота № 4 — професійне ООП та система типів Python

**Варіант 3: інтернет-магазин**

## Запуск

Потрібен Python 3.10 або новіший. З кореня проєкту виконайте:

```powershell
python main.py
python -m mypy --strict main.py shop
```

Зовнішні бібліотеки для запуску програми не потрібні. Для статичної перевірки встановлено mypy 1.18.2.

## Структура

- `shop/value_objects.py` — незмінний value object `Money`.
- `shop/models.py` — `Category`, `Product`, `InventoryItem`, `Cart`, `CartItem`, `StoreCatalog`.
- `shop/repositories.py` — generic repository `InMemoryRepository[T]` і `Repository` protocol.
- `shop/services.py` — знижки, payment/notifier protocols, checkout та inventory application services, `TypedDict` payload.
- `main.py` — складений сценарій демонстрації всіх основних операцій.
- `Звіт_ЛР4_варіант_3.docx` — оформлений звіт із теорією, діаграмою, результатом запуску та аналізом вимог.

Імітатор платежу демонстраційний: він не звертається до банку і не списує кошти.

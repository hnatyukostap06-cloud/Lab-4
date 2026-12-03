"""Runnable demonstration of laboratory work 4, variant 3."""
from decimal import Decimal
from shop.models import Category, Cart, InventoryItem, Product, StoreCatalog
from shop.repositories import InMemoryRepository
from shop.services import CheckoutService, ConsoleNotifier, DemoPaymentGateway, InventoryService, PercentageDiscount
from shop.value_objects import Money


def main() -> None:
    electronics = Category(1, "Електроніка", "Комп'ютерна техніка та аксесуари")
    home = Category(2, "Для дому", "Корисні товари для дому")
    laptop = Product(1, "Ноутбук Orion", electronics, Money(Decimal("32999.99")), "Ноутбук для навчання")
    mouse = Product(2, "Миша Nova", electronics, Money(Decimal("899.00")), "Бездротова миша")
    lamp = Product(3, "Настільна лампа", home, Money(Decimal("1450.00")), "LED лампа")

    catalog = StoreCatalog()
    for product in (laptop, mouse, lamp):
        catalog.add(product)
    stock = [InventoryItem(laptop, 4), InventoryItem(mouse, 25), InventoryItem(lamp, 8)]
    print("=== Каталог інтернет-магазину ===")
    for product in catalog:
        print(f"{product} | категорія: {product.category.name}")
    print("Пошук 'миша':", [p.name for p in catalog.search("миша")])
    print("Електроніка:", [p.name for p in catalog.by_category(electronics)])
    print("Найдорожчий товар:", catalog.most_expensive())
    print("Вартість запасів:", sum((item.stock_value.amount for item in stock), Decimal("0")), "UAH")
    stock[0].take(1)
    print("Залишок ноутбуків після продажу:", stock[0].quantity)

    cart = Cart()
    cart.add(laptop)
    cart.add(mouse, 2)
    cart.add(mouse)
    print(f"Кошик: {len(cart)} одиниці, проміжна сума {cart.total}")
    checkout = CheckoutService(DemoPaymentGateway(), ConsoleNotifier(), PercentageDiscount(10))
    result = checkout.checkout(cart, "student@example.com")
    print(f"До сплати зі знижкою: {result.charged}")
    repository: InMemoryRepository[Product] = InMemoryRepository()
    inventory = InventoryService(repository)
    inventory.register(laptop)
    print("Товар з repository:", inventory.find(1))


if __name__ == "__main__":
    main()

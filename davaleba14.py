import csv
import os
from datetime import datetime

PRODUCTS_FILE = "products.csv"
LOG_FILE = "log.txt"


# ლოგირება


def log_action(username, action, extra=None):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{timestamp}] USER={username} | ACTION={action}"
    if extra:
        line += f" | {extra}"
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(line + "\n")


# CSV


def load_products():
    """products.csv-დან პროდუქტების სიის ჩატვირთვა."""
    if not os.path.exists(PRODUCTS_FILE):

        with open(PRODUCTS_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["id", "name", "price", "stock"])
            writer.writeheader()
        return []

    products = []
    with open(PRODUCTS_FILE, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            products.append({
                "id":    int(row["id"]),
                "name":  row["name"],
                "price": float(row["price"]),
                "stock": int(row["stock"]),
            })
    return products


def save_products(products):
    """პროდუქტების სიის products.csv-ში შენახვა."""
    with open(PRODUCTS_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["id", "name", "price", "stock"])
        writer.writeheader()
        writer.writerows(products)


# ფუნქციები


def show_all_products(username):
    products = load_products()
    log_action(username, "VIEW_ALL_PRODUCTS")

    if not products:
        print("\n  პროდუქტები არ მოიძებნა.\n")
        return

    print("\n" + "─" * 50)
    print(f"  {'ID':<6} {'სახელი':<15} {'ფასი':>8} {'რაოდენობა':>12}")
    print("─" * 50)
    for p in products:
        print(f"  {p['id']:<6} {p['name']:<15} {p['price']:>8.2f} {p['stock']:>12}")
    print("─" * 50 + "\n")


def get_product_by_id(username):
    try:
        pid = int(input("  პროდუქტის ID: "))
    except ValueError:
        print("  ⚠️  ID უნდა იყოს მთელი რიცხვი.\n")
        return

    products = load_products()
    log_action(username, "GET_PRODUCT", f"PRODUCT_ID={pid}")

    product = next((p for p in products if p["id"] == pid), None)
    if product:
        print(f"\n  ID:         {product['id']}")
        print(f"  სახელი:     {product['name']}")
        print(f"  ფასი:       {product['price']:.2f}")
        print(f"  რაოდენობა: {product['stock']}\n")
    else:
        print(f"  ⚠️  ID={pid} პროდუქტი ვერ მოიძებნა.\n")


def add_product(username):
    name = input("  სახელი: ").strip()
    if not name:
        print("  ⚠️  სახელი ვერ იქნება ცარიელი.\n")
        return

    try:
        price = float(input("  ფასი: "))
        stock = int(input("  რაოდენობა: "))
    except ValueError:
        print("  ⚠️  ფასი და რაოდენობა უნდა იყოს რიცხვები.\n")
        return

    products = load_products()


    new_id = max((p["id"] for p in products), default=0) + 1
    new_product = {"id": new_id, "name": name, "price": price, "stock": stock}
    products.append(new_product)
    save_products(products)

    log_action(username, "ADD_PRODUCT", f"NAME={name}")
    print(f"\n  ✅ პროდუქტი დამატებულია (ID={new_id}).\n")


def delete_product(username):
    try:
        pid = int(input("  წასაშლელი პროდუქტის ID: "))
    except ValueError:
        print("  ⚠️  ID უნდა იყოს მთელი რიცხვი.\n")
        return

    products = load_products()
    new_list = [p for p in products if p["id"] != pid]

    log_action(username, "DELETE_PRODUCT", f"PRODUCT_ID={pid}")

    if len(new_list) == len(products):
        print(f"  ⚠️  ID={pid} პროდუქტი ვერ მოიძებნა.\n")
    else:
        save_products(new_list)
        print(f"  ✅ პროდუქტი ID={pid} წაშლილია.\n")


# მენიუ


MENU = """
╔══════════════════════════════╗
║   პროდუქტების მართვა         ║
╠══════════════════════════════╣
║  1. Show all products        ║
║  2. Get product by id        ║
║  3. Add product              ║
║  4. Delete product           ║
║  5. Exit                     ║
╚══════════════════════════════╝"""

ACTIONS = {
    "1": show_all_products,
    "2": get_product_by_id,
    "3": add_product,
    "4": delete_product,
}

def main():
    username = input("Enter your name: ").strip() or "Unknown"
    print(f"\n  გამარჯობა, {username}! 👋")

    while True:
        print(MENU)
        choice = input("  აირჩიე მოქმედება: ").strip()

        if choice == "5":
            print(f"\n  ნახვამდის, {username}! 👋\n")
            break
        elif choice in ACTIONS:
            ACTIONS[choice](username)
        else:
            print("  ⚠️  არასწორი არჩევანი. სცადე თავიდან.\n")


if __name__ == "__main__":
    main()
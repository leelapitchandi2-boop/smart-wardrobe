import csv
import random

FILENAME = "wardrobe.csv"
FIELDS = ["name", "category", "color", "occasion"]


def load_wardrobe():
    wardrobe = []
    try:
        with open(FILENAME, newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                wardrobe.append({
                    "name": (row.get("name") or "").strip().lower(),
                    "category": (row.get("category") or "").strip().lower(),
                    "color": (row.get("color") or "").strip().lower(),
                    "occasion": (row.get("occasion") or "").strip().lower(),
                })
        print("Wardrobe loaded successfully.")
    except FileNotFoundError:
        print("No saved wardrobe found yet; starting fresh.")
    return wardrobe


def save_wardrobe(wardrobe):
    with open(FILENAME, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(wardrobe)
    print("Wardrobe saved successfully.")


def add_clothing(wardrobe):
    try:
        number = int(input("Enter the number of clothes you want to add: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    for _ in range(number):
        item = {
            "name": input("Enter the name of the clothing: ").strip().lower(),
            "category": input("Enter the category of the clothing: ").strip().lower(),
            "color": input("Enter the color of the clothing: ").strip().lower(),
            "occasion": input("Enter the occasion: ").strip().lower(),
        }
        wardrobe.append(item)
        print("Saved successfully.")


def print_item(item):
    print("---------------------")
    print("name:", item["name"])
    print("category:", item["category"])
    print("color:", item["color"])
    print("occasion:", item["occasion"])
    print("---------------------")


def view_wardrobe(wardrobe):
    print("Total clothes you have:", len(wardrobe))
    for item in wardrobe:
        print_item(item)


def search_clothing(wardrobe):
    query = input("Enter the clothing (name/color): ").strip().lower()
    matches = [
        item for item in wardrobe
        if item["name"] == query or item["color"] == query
    ]
    if not matches:
        print("Oops, no such clothes found.")
        return
    for item in matches:
        print_item(item)


def filter_by_category(wardrobe):
    while True:
        category = input("Enter the category you want to filter: ").strip().lower()
        matches = [item for item in wardrobe if item["category"] == category]
        if not matches:
            print("Oops, no such clothing found.")
        else:
            for item in matches:
                print_item(item)

        if input("Do you want to filter again (y/n)? ").strip().lower() != "y":
            break


def generate_outfit(wardrobe):
    occasion = input("Enter occasion (college/casual/party/formal): ").strip().lower()
    tops, bottoms, dresses = [], [], []

    for item in wardrobe:
        if item["occasion"] == occasion:
            cat = item["category"]
            if cat in ("top", "tops", "shirt", "t-shirt"):
                tops.append(item)
            elif cat in ("bottom", "bottoms", "jeans", "trousers", "pants", "skirt"):
                bottoms.append(item)
            elif cat in ("dress", "kurti", "dresses"):
                dresses.append(item)

    if tops and bottoms:
        top = random.choice(tops)
        bottom = random.choice(bottoms)
        print("------------ Your Outfit Recommendation ------------")
        print("Top:", top["name"], f"({top['color']})")
        print("Bottom:", bottom["name"], f"({bottom['color']})")
        print("--------------------------------------------------")
    elif dresses:
        dress = random.choice(dresses)
        print("------------ Your Outfit Recommendation ------------")
        print("Dress:", dress["name"], f"({dress['color']})")
        print("--------------------------------------------------")
    else:
        print("No matching clothes found for that occasion.")



    wardrobe = load_wardrobe()

    while True:
        print("\n-------- SMART WARDROBE --------")
        print("1. Add clothes")
        print("2. View wardrobe")
        print("3. Search clothing")
        print("4. Filter by category")
        print("5. Generate outfit")
        print("6. Save wardrobe")
        print("7. Exit")

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Bruh, give a valid number.")
            continue

        if choice == 1:
            add_clothing(wardrobe)
        elif choice == 2:
            view_wardrobe(wardrobe)
        elif choice == 3:
            search_clothing(wardrobe)
        elif choice == 4:
            filter_by_category(wardrobe)
        elif choice == 5:
            generate_outfit(wardrobe)
        elif choice == 6:
            save_wardrobe(wardrobe)
        elif choice == 7:
            save_wardrobe(wardrobe)
            print("Thank you for using the smart wardrobe application.")
            break
        else:
            print("Bruh, give a valid choice.")

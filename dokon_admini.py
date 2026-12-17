
books = [
    {"book": "Temur tuzuklari", "price": 11},
    {"book": "Don Kixot", "price": 7},
]

password = "kitob2026"
attempts = 4
is_valid = False

menu = """1. Kitoblar
2. Kitob qo'shish
3. Narxni o'zgartirish
4. Kitobni o'chirish
5. Chiqish"""

while attempts > 0 and is_valid == False:
    entered = input("Parol: ")
    if entered == password:
        is_valid = True
    else:
        attempts -= 1
        if attempts > 0:
            print("Qolgan urinish:", attempts)

if attempts == 0:
    print("Kirish bloklandi")

while is_valid == True:
    print()
    print(menu)
    choice = input("Tanlang (1-5): ")

    if choice == "1":
        if len(books) == 0:
            print("Do'konda kitob yo'q")
        else:
            print("--- KITOBLAR ---")
            for b in books:
                print(b["book"], "- $", b["price"])

    elif choice == "2":
        name = input("Yangi kitob nomi: ")
        found = False
        for b in books:
            if b["book"] == name:
                found = True
                break

        if found == True:
            print("Bu kitob bor")
        else:
            try:
                price = int(input("Narxi ($): "))
            except ValueError:
                print("Faqat son kiriting!")
            else:
                books.append({"book": name, "price": price})
                print("Kitob qo'shildi!")

    elif choice == "3":
        name = input("Kitob nomi: ")
        found = False
        for b in books:
            if b["book"] == name:
                found = True
                try:
                    new_price = int(input("Yangi narx ($): "))
                except ValueError:
                    print("Faqat son kiriting!")
                else:
                    b["price"] = new_price
                    print("Narx o'zgardi!")
                break

        if found == False:
            print("Bunday kitob yo'q")

    elif choice == "4":
        name = input("O'chiriladigan kitob nomi: ")
        found = False
        for b in books:
            if b["book"] == name:
                books.remove(b)
                print("Kitob o'chirildi!")
                found = True
                break

        if found == False:
            print("Bunday kitob yo'q")

    elif choice == "5":
        is_valid = False

class Shop:
    def __init__(self, name, location):
        self.name = name
        self.location = location
        self.products = {}

    
    def add_product(self, name, price):
        if name in self.products:
            print(f"{name} maxsulot allaqachon mavjud")
        else:
            self.products[name] = price
            print(f"{name} maxsulot {price} summada qo'shildi")


    def delete_product(self, name):
        if name in self.products:
            del self.products[name]
        else:
            print(f"{name} bunday maxsulot mavjud emas")


    def update_product(self, name, new_price):
        if name in self.products:
            self.products[name] = new_price
            print(f"{name} maxsulotini narxi o'zgartirildi ({new_price})")
        else:
            print(f"{name} do'konda mavjud emas")


    def show_product(self):
        if not self.products:
            print("do'konda maxsulot mavjud emas")
        else:
            print("Do'kondagi maxsulotlar")
            for name, price in self.products.items():
                print(f"{name}: {price}")

    def sell_product(self, name, price):
        if name in self.products:
            if self.products[name] == price:
                del self.products[name]
                print(f"{name} maxsuloti {price} da sotildi")
            else:
                print(f"{name} maxsulotining narxi {self.products[name]} so'm, {price} taklif qildingiz")
        else:
            print(f"{name} do'konda mavjud emas")


    def menu():
        shop = Shop(name=market.name, location=market.location)
        while True:
            print("\n1.Maxsulot qo'shish")
            print("2.Maxsulot o'chirish")
            print("3.Maxsulot narxini yangilash")
            print("4.Maxsulotlarni ko'rish")
            print("5.Maxsulot sotish")
            print("6.Chiqish")
            
            choice = int(input("Tanlovingizni kiriring: "))
            if choice == 1:
                name = input("Maxsulot nomini kiriting: ")
                price = float(input("Maxsulot narxini kiriting: "))
                shop.add_product(name, price)

            elif choice == 2:
                name = input("O'chirmoqchi bo'lgan maxsulot nomini kiring: ")
                shop.delete_product(name)

            elif choice == 3:
                name = input("Yangilanadigan maxsulot nomini kiriting: ")
                new_price = float(input("Yangi narxni kiriting: "))
                shop.update_product(name, new_price)

            elif choice == 4:
                shop.show_product()

            elif choice == 5:
                name = input("Sotiladigan maxsulot nomini kiritng: ")
                price = float(input("Sotiladigan maxsulot narxini kiritng: "))
                shop.sell_product(name, price)

            elif choice == 6:
                print("Dasturdan chiqildi")
                break
            else:
                print("Noto'g'ri tanlov")


market = Shop(input("Do'kon nomini kiriting: "), input("Do'kon joylashuvini kiriting: "))
print(f"\n{market.name} nomli do'kon {market.location} da ochildi")
Shop.menu() 
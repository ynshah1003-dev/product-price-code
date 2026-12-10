class Store:
  def __init__(self):
    self.products = {}
  def add_product(self,code,price):
    self.products[code] = price
  def display_menu(self):
    print("Item Code\t Price")
    for code, price in self.products.items():
      print(f"{code}\t\t{price}")
  def generate_bill(self, quantities):
    print("\n********************Bill***********************")
    print("ITEM\t PRICE QUANTITY\t SUBTOTAL")
    total = 0
    for code, quantity in quantities.items():
      price = self.products[code]
      subtotal = price * quantity
      total =+ subtotal
      print(f"{code}\t {price}\t {quantity}\t {subtotal}")
    print("*****************************************")
    print(f"Total={total}")
  # Exampple usage:
  store = Store()

# Adding products to the store
store.add_product("milk",30)
store.add_product("apple",35)
store.add_product("gems",40)

# Diplay
store.display_menu()

# input
num_items = int(input("enter no of items: "))
quantities = {}
for _ in range(num_items):
  code = input("enter code:")
  quantity = int(input(f"Enter quantity of {code}:"))
  quantities[code]=quantuty

store.generate_bill(quantities)

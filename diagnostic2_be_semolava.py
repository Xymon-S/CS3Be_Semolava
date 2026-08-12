plain_pizza = 10.00
pepperoni = 1.50
mushrooms = 1.50
extra_cheese = 1.50

print("Please enter your toppings, or leave it as plain by typing done.")
while True:
    topping_count = (input("Enter a topping. "))
    if topping_count == pepperoni:
        print("Pepperoni added.")
    elif topping_count == mushrooms:
        print("Mushrooms added.")
    elif topping_count == extra_cheese:
        print("Mushrooms added.")
    elif topping_count == "done":
        break
    else:
        print("Please select a valid option.")

def calculate_total(topping_count):
    total_cost = plain_pizza + topping_count
    return total_cost
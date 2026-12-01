# Name: Antonio Augusto Vilas Boas Papi Correa
# Student number: A00082979
# Software Development 1

apple_price = 0.30
orange_price = 0.45
strawberries_punnet_price = 2.30
potatoes_bag_price = 3.35
numbers_items_price = 3
discount_1 = 0.05
discount_2 = 0.1

numbers_apples = 0
numbers_oranges = 0
number_punnet_strawberries = 0
number_bag_potatoes = 0

# A user has a username and password stored in the system
user_store_login = "Augusto"
user_store_password = "Groce9"

print("")
print("*"*55)
print("\t\t Welcome to Smith's Greengroceries!")
print("*"*55)
login_user = input("Enter your login: ")
password_user = input("Enter the password: ")
print("*"*55)
print("\t- Apples at 30 cent each")
print("\t- Oranges at 45 cent each")
print("\t- Strawberries €2.30 per punnet (customers can only buy punnets)")
print("\t- 1 punnet of strawberries = €2.30")
print("\t- Potatoes €3.25 per 5KG (customers can only buy 5KG bags)")
print("\t- 5kg potatoes = €3.25")
print("")

items_purchase = 0
price_apples_purchase = 0
price_orange_purchase = 0
price_punnet_strawberries = 0
price_bag_potatoes = 0

if login_user == user_store_login and len(login_user) == 7 and password_user == user_store_password and len(password_user) == 6:
    print("Valid username and password! Proceeding with the purchase system...")

    numbers_apples = int(input("Please input the number of apples you would like to buy: "))
    if numbers_apples != 0:
        items_purchase += 1
        if items_purchase <= 3:
            price_apples_purchase = numbers_apples * apple_price
        else:
            print("You are only able to buy 3 types of items.")
            print("Ex: 1 orange, 2 apples and 1 bag of potatoes.")

    numbers_oranges = int(input("Please input the number of oranges you would like to buy: "))
    if numbers_oranges != 0:
        items_purchase += 1
        if items_purchase <= 3:
            price_orange_purchase = numbers_oranges * orange_price
        else:
            print("You are only able to buy 3 types of items.")
            print("Ex: 1 orange, 2 apples and 1 bag of potatoes.")

    number_punnet_strawberries = int(input("Please input the number of strawberries punnet you would like to buy: "))
    if number_punnet_strawberries != 0:
        items_purchase += 1
        if items_purchase <= 3:
            price_punnet_strawberries = number_punnet_strawberries * strawberries_punnet_price
        else:
            print("You are only able to buy 3 types of items.")
            print("Ex: 1 orange, 2 apples and 1 bag of potatoes.")

    number_bag_potatoes = int(input("Please input the number of potatoes bag you would like to buy: "))
    if number_bag_potatoes != 0:
        items_purchase += 1
        if items_purchase <= 3:
            price_bag_potatoes = number_bag_potatoes * potatoes_bag_price
        else:
            print("You are only able to buy 3 types of items.")
            print("Ex: 1 orange, 2 apples and 1 bag of potatoes.")

    print(f"Quantity of items on purchase: {items_purchase}")
    print("")
    print(f"Apple: {numbers_apples}\tItem total: €{price_apples_purchase}")
    print(f"Orange: {numbers_oranges}\tItem total: €{price_orange_purchase:.2f}")
    print(f"Strawberries: {number_punnet_strawberries:.2f}\tItem total: €{price_punnet_strawberries:.2f}")
    print(f"Bag potato: {number_bag_potatoes}\tItem total: €{price_bag_potatoes:.2f}")

    total_amount_purchase = price_apples_purchase + price_orange_purchase + price_punnet_strawberries + price_bag_potatoes
    print(f"The total {total_amount_purchase:.2f}")

    if 20 < total_amount_purchase and total_amount_purchase > 40:
        total_amount_with_discount = total_amount_purchase * discount_1
        print(f"Discount of {discount_1}%")
        print(f"The total {total_amount_with_discount:.2f}")
    elif total_amount_purchase >= 40:
        total_amount_with_discount = total_amount_purchase * discount_2
        print(f"Discount of {discount_2}%")
        print(f"The total {total_amount_with_discount:.2f}")
    else:
        print("No discount applied.")
        print(f"The total {total_amount_purchase:.2f}")

else:
    print("Your login and password doesnt match!")






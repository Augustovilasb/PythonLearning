numbers_coffees = int(input("How many coffees would u like: "))
numbers_sandwichs = int(input("How many sandwichs would u like: "))
cash_payment = float(input("How much would you like to pay: "))
code_discount = input("Please, input your code to discount if you have one: ").upper()

PRICE_COFFEE = 3.20
PRICE_SANDWICH = 6.50
VAT = 0.135
DISCOUNT = 0.10

# products prices with no VAT
coffee_price_no_vat = PRICE_COFFEE / (VAT + 1)
sandwich_price_no_vat = PRICE_SANDWICH / (VAT + 1)

# VAT included on price
coffee_vat = PRICE_COFFEE - coffee_price_no_vat
sandwich_vat = PRICE_SANDWICH - sandwich_price_no_vat

# VAT purchase product
coffe_vat_final = coffee_vat * numbers_coffees
sandwich_vat_final = sandwich_vat * numbers_sandwichs

# Final price with VAT
coffee_final_price_with_vat = numbers_coffees * PRICE_COFFEE
sandwich_final_price_with_vat = numbers_sandwichs * PRICE_SANDWICH

# Final price no VAT
coffe_final_price_no_vat = numbers_coffees * coffee_price_no_vat
sandwich_final_price_no_vat = numbers_sandwichs *sandwich_price_no_vat

# Total payment with and without VAT
total_vat_per_product = coffee_vat + sandwich_vat
total_vat_final = coffe_vat_final + sandwich_vat_final
total_final_price_with_vat = coffee_final_price_with_vat + sandwich_final_price_with_vat
total_final_price_no_vat = coffe_final_price_no_vat + sandwich_final_price_no_vat

# Difference vat and no vat
total_difference = total_final_price_with_vat - total_final_price_no_vat

valid_discount = False

if len(code_discount) == 7 and code_discount.__contains__("-"):
    hyphen_index = code_discount.index("-")
    code_discount_part1 = code_discount[:hyphen_index]
    code_discount_part2 = code_discount[hyphen_index + 1:]
    if code_discount_part1[0] == "L" and code_discount_part1[1] == "C":
        if code_discount_part2.isdigit() and len(code_discount_part2) == 4:
            valid_discount = True

if valid_discount:
    print("Loyalty card recognised, you got 10% off.")
    discount_value = total_final_price_with_vat * DISCOUNT
elif code_discount != "":
    print("Loyalty card not recognised, you got 0% off.")
    discount_value = 0
else:
    discount_value = 0

price_discount_total = total_final_price_with_vat - discount_value

print("")
print("-" * 10 + "COFFEE RECEIPT" + "-" * 10)
print(f"{numbers_coffees} x Coffees: €{coffee_final_price_with_vat:.2f}")
print(f"{numbers_sandwichs} x Sandwiches: €{sandwich_final_price_with_vat:.2f}")

if discount_value != 0:
    print(f"Loyalty discount (10%): €{discount_value:.2f}")
else:
    print(f"Loyalty discount (10%): €0.00")

print("-" * 34)
print(f"TOTAL: €{price_discount_total:.2f}")

final_payment_vat = price_discount_total / (VAT + 1)
final_vat = price_discount_total - final_payment_vat

print(f"excl. VAT €{final_payment_vat:.2f} / VAT €{final_vat:.2f}")
print(f"Cash: €{cash_payment:.2f}")

if cash_payment >= price_discount_total:
    change = cash_payment - price_discount_total
    print(f"Change: €{change:.2f}")
else:
    money_left = price_discount_total - cash_payment
    print("Not enough money!")
    print(f"Money missing: €{money_left:.2f}")

print("-" * 10 + "COFFEE RECEIPT" + "-" * 10)

# fucntion to calculate discount 
def calculate_discount(price, discount_percent):
    if discount_percent >= 0.20:
        final_price = price - (price * discount_percent)
        return final_price
    else:
        return price
     #ASK USER FOR INPUT
price = float(input("Enter the price of the item: "))
discount_percent = float(input("Enter the discount percentage (as a decimal): "))

# calling the function and displaying the result
final_price = calculate_discount(price, discount_percent)

print("the final price after discount is:", final_price)
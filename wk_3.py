def calculate_discount(price, discount_percent):
    """
    Calculate the discounted price based on the original price and discount percentage.

    :param price: Original price of the item
    :param discount_percent: Discount percentage to apply
    :return: Discounted price
    """
    if discount_percent >= 20:
        discount = price * (discount_percent / 100)
        final_price = price - discount
        return final_price
    else:
        return price

# Prompt user for input
original_price = float(input("Enter the original price: "))
discount_percentage = float(input("Enter the discount percentage: "))

# Calculate and display final price
final_price = calculate_discount(original_price, discount_percentage)

if discount_percentage >= 20:
    print(f"Final price after {discount_percentage}% discount: {final_price:.2f}")
else:
    print(f"No discount applied. Original price: {final_price:.2f}")
    
    
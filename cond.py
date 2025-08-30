def calculate_discount(price, discount_percent):
  """
  Calculates the final price after applying a discount, if eligible.

  Args:
    price (float): The original price of the item.
    discount_percent (float): The discount percentage.

  Returns:
    float: The final price after the discount, or the original price if no discount was applied.
  """
  if discount_percent >= 20:
    discount_amount = price * (discount_percent / 100)
    final_price = price - discount_amount
    return final_price
  else:
    return price

# Get user input
try:
  original_price = float(input("Enter the original price of the item: "))
  discount_percentage = float(input("Enter the discount percentage: "))

  # Calculate and print the final price
  final_price = calculate_discount(original_price, discount_percentage)
  
  if final_price < original_price:
    print(f"The final price after the discount is: ${final_price:.2f}")
  else:
    print(f"The original price is retained (discount too low): ${final_price:.2f}")

except ValueError:
  print("Invalid input. Please enter numerical values for the price and discount percentage.")
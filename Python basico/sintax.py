print("Welcome to the Python Syntax Practice Program!")
print("This program will demonstrate various Python syntax features.")
option = input("Please choose an option (1-7):\n1. Product Price with Discount\n2. Time Control\n3. Consecutive Sum\n4. Number Check or Sum\n5. Temperature Conversion\n6. Multiplication Table\n7. Exit program\nEnter your choice: ")
print("\nYou selected option:", option)

while option != "7":
    match option:
        case "1":
            # PRECIO DEL PRODUCTO CON DESCUENTO
            print("You have selected the Product Price with Discount option.")
            product_price = int(input("Enter the product price: "))
            print("The product price is:", product_price)
            if product_price >= 100:
                discount_percentage = 10
                final_price = product_price - \
                    (product_price * discount_percentage / 100)
                print("The final price after discount of 10% is:", final_price)
            elif product_price < 100:
                discount_percentage = 2
                final_price = product_price - \
                    (product_price * discount_percentage / 100)
                print("The final price after discount of 2% is:", final_price)

        case "2":
            # CONTROL DE TIEMPO
            print("You have selected the Time Control option.")
            secs = int(input("Enter the number of seconds: "))

            if secs < 600:
                remaining_secs = 600 - secs
                print("Remaining seconds to reach 10 minutes:", remaining_secs)
            elif secs > 600:
                print("You have exceeded 10 minutes.")
            elif secs == 600:
                print("You have reached exactly 10 minutes.")

        case "3":
            # SUMA CONSECUTIVA:
            print("You have selected the Consecutive Sum option.")
            number = int(input("Enter a number: "))
            result = 0
            for i in range(1, number + 1):
                old_result = result
                result += i
                print(f"Adding {i} to {old_result}, current sum is: {result}")
            print("The sum of consecutive numbers from 1 to {} is: {}".format(
                number, result))

        case "4":
            # Number Check and Sum:
            print("You have selected the Number Check or Sum option.")
            counter = 1
            user_numbers = []
            while counter <= 3:
                number = int(input("Enter a number: "))
                user_numbers.append(number)
                counter += 1

            user_numbers_sum = sum(user_numbers)

            if 30 in user_numbers:
                print("Correct, the number 30 is in the list.")
            elif user_numbers_sum == 30:
                print("Correct, the sum of the numbers is 30.")
            else:
                print(
                    "Incorrect, neither the number 30 is in the list nor the sum of the numbers is 30.")

        case "5":
            # Temperature Conversion:
            print("You have selected the Temperature Conversion option.")
            temperature_celsius = float(
                input("Enter the temperature in Celsius: "))
            temperature_fahrenheit = (temperature_celsius * 9/5) + 32
            temperature_kelvin = temperature_celsius + 273.15

            print(
                f"The temperature in Fahrenheit is: {temperature_fahrenheit:.2f}°F")
            print(f"The temperature in Kelvin is: {temperature_kelvin:.2f} K")
            print(
                f"The temperature in Celsius is: {temperature_celsius:.2f}°C")

        case "6":
            # Multiplication Table:
            print("You have selected the Multiplication Table option.")
            number = int(
                input("Enter a number (from 1 to 10) to display its multiplication table: "))

            if number > 0 and number <= 10:

                print(f"Multiplication table for {number}:")
                for i in range(1, 13):
                    product = number * i
                    print(f"{number} x {i} = {product}")
            else:
                print("You should enter a number between 0 and 10.")

        case _:
            print("Invalid option selected. Please choose a number between 1 and 7.")

    print("\nReturning to the main menu...\n")
    option = input("Please choose an option (1-7):\n1. Product Price with Discount\n2. Time Control\n3. Consecutive Sum\n4. Number Check or Sum\n5. Temperature Conversion\n6. Multiplication Table\n7. Exit program\nEnter your choice: ")

print("\nThank you for using the Python Syntax Practice Program! Goodbye!")

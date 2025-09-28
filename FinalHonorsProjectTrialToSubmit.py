def displaySoupsSaladMenu():
    print("Great! Below is our Soups & Salads menu!")
    print("------------------------------------------")
    print("|             Soups & Salads             |")
    print("------------------------------------------")
    print("1) Garden Salad                      $7.99")
    print("2) Caesar Salad                      $7.99")
    print("3) Tomato Soup                       $8.99")
    print("4) French Onion Soup                 $8.99")
    print("5) Chicken Soup                      $8.99")

def displayAppetizersMenu():
    print("Great! Below is our Appetizers menu!")
    print("------------------------------------------")
    print("|              Appetizers                |")
    print("------------------------------------------")
    print("1) Fried Calamari                    $7.99")
    print("2) Beef Sliders                      $5.99")
    print("3) Chicken Dumplings                 $6.99")
    print("4) Stuffed Mushrooms                 $5.99")
    print("5) Nachos                            $6.99")

def displayMainCourseMenu():
    print("Great! Below is our Main Course menu!")
    print("------------------------------------------")
    print("|             Main Courses               |")
    print("------------------------------------------")
    print("1) Shrimp Scampi                    $18.99")
    print("2) Steak and Potatoes               $21.99")
    print("3) Chicken Alfredo                  $17.99")
    print("4) Spaghetti and Meatballs          $17.99")
    print("5) Salmon and Rice                  $22.99")
    print("6) Lobster Pasta                    $23.99")

def displayDessertsMenu():
    print("------------------------------------------")
    print("|               Desserts                 |")
    print("------------------------------------------")
    print("1) Tiramisu                          $7.99")
    print("2) Cheesecake                        $8.99")
    print("3) Creme Brulee                      $9.99")
    print("4) Chocolate Lava Cake               $7.99")
    print("5) Apple Pie                         $7.99")

def displayDrinksMenu():
    print("------------------------------------------")
    print("|               Drinks                   |")
    print("------------------------------------------")
    print("1) Orange Juice                      $2.99")
    print("2) Lemonade                          $3.99")
    print("3) Coca Cola                         $2.99")
    print("4) Sprite                            $2.99")
    print("5) Strawberry Smoothie               $3.99")

def displayKidsMenu():
    print("------------------------------------------")
    print("|              Kids Menu                 |")
    print("------------------------------------------")
    print("1) Chicken Nuggets and French Fries  $7.99")
    print("2) Mozzarella Sticks                 $5.99")
    print("3) Cheeseburger                      $7.99")
    print("4) Mac and Cheese                    $5.99")

def calculatePrice(foodNames):
    prices = {"Garden Salad": 7.99, "Caesar Salad": 7.99, "Tomato Soup": 8.99, "French Onion Soup": 8.99, "Chicken Soup": 8.99,
              "Fried Calamari": 7.99, "Beef Sliders": 5.99, "Chicken Dumplings": 6.99, "Stuffed Mushrooms": 5.99, "Nachos": 6.99,
              "Shrimp Scampi": 18.99, "Steak and Potatoes": 21.99, "Chicken Alfredo": 17.99, "Spaghetti and Meatballs": 17.99,
              "Salmon and Rice": 22.99, "Lobster Pasta": 23.99,
              "Tiramisu": 7.99, "Cheesecake": 8.99, "Creme Brulee": 9.99, "Chocolate Lava Cake": 7.99, "Apple Pie": 7.99,
              "Orange Juice": 2.99, "Lemonade": 3.99, "Coca Cola": 2.99, "Sprite": 2.99, "Strawberry Smoothie": 3.99,
              "Chicken Nuggets and French Fries": 7.99, "Mozzarella Sticks": 5.99, "Cheeseburger": 7.99, "Mac and Cheese": 5.99}
    return prices.get(foodNames, 0)

def menuChoices():
    print("1) Press 1 if you'd like to see the Soups & Salads menu")
    print("2) Press 2 if you'd like to see the Appetizers menu")
    print("3) Press 3 if you'd like to see the Main Courses menu")
    print("4) Press 4 if you'd like to see the Desserts menu")
    print("5) Press 5 if you'd like to see the Drinks menu")
    print("6) Press 6 if you'd like to see the Kids menu")
    print("7) Press 7 to exit")

def main():
    selected_items = []
    selected_prices = []
    total_price = 0.0
    tax_rate = 0.15
    tax_amount = 0.0
    final_price = 0.0
    tip_10 = 0.10
    tip_15 = 0.15
    tip_20 = 0.20
    name = input("What is your name: ")
    print("Hi", name, "!Welcome to Pasta Palace!")
    userMenuChoice = 0
    while userMenuChoice != 7:
        menuChoices()
        userMenuChoice = int(input("Please enter a number from the menu to begin to order!"))
        if userMenuChoice == 1:
            displaySoupsSaladMenu()
            order = input("What would you like to order?")
            quantity = int(input("Great! How many of those would you like?"))
            price = calculatePrice(order) * quantity
            if price:
                total_price += price
                tax_amount = tax_rate * total_price
                final_price = total_price + tax_amount
                print(f"Your price so far for {order} is: ${price:.2f}")
                selected_items.append(order)
                selected_prices.append(price)
                continueOrder = input("Would you like to continue ordering? yes/no")
                if continueOrder.lower() == "yes":
                    print("Great! Here are our options for menus again!")

                if continueOrder.lower() == "no":
                    tip_choice = input("Would you like to tip your server today? yes/no")
                    if tip_choice.lower() == "yes":
                        tip_rate = int(input("Great! Please select your tipping options: 10%, 15%, or 20%"))
                        if tip_rate == 10:
                            tip_amount = tip_10 * total_price
                            tip_tax_final_price = total_price + tip_amount + tax_amount
                            print(f"You're final total cost is: ${total_price:.2f}")
                            print(f"Your tax amount is: ${tax_amount:.2f}")
                            print(f"Plus tax, your final price is: ${final_price:.2f}")
                            print(f"Your tip amount is: ${tip_amount:.2f}")
                            print(f"With tax and tip altogether, your official final price is: ${tip_tax_final_price:.2f}")
                            print("Here are the items you ordered:")
                            print("Selected items: ", selected_items)
                            print("Prices of selected items: ", selected_prices)
                            break
                        elif tip_rate == 15:
                            tip_amount = tip_15 * total_price
                            tip_tax_final_price = total_price + tip_amount + tax_amount
                            print(f"You're final total cost is: ${total_price:.2f}")
                            print(f"Your tax amount is: ${tax_amount:.2f}")
                            print(f"Plus tax, your final price is: ${final_price:.2f}")
                            print(f"Your tip amount is: ${tip_amount:.2f}")
                            print(f"With tax and tip altogether, your official final price is: ${tip_tax_final_price:.2f}")
                            print("Here are the items you ordered:")
                            print("Selected items: ", selected_items)
                            print("Prices of selected items: ", selected_prices)
                            break
                        elif tip_rate == 20:
                            tip_amount = tip_20 * total_price
                            tip_tax_final_price = total_price + tip_amount + tax_amount
                            print(f"You're final total cost is: ${total_price:.2f}")
                            print(f"Your tax amount is: ${tax_amount:.2f}")
                            print(f"Plus tax, your final price is: ${final_price:.2f}")
                            print(f"Your tip amount is: ${tip_amount:.2f}")
                            print(f"With tax and tip altogether, your official final price is: ${tip_tax_final_price:.2f}")
                            print("Here are the items you ordered:")
                            print("Selected items: ", selected_items)
                            print("Prices of selected items: ", selected_prices)
                            break
                    elif tip_choice.lower() == "no":
                        print(f"You're final total cost is: ${total_price:.2f}")
                        print(f"Your tax amount is: ${tax_amount:.2f}")
                        print(f"Plus tax, your final price is: ${final_price:.2f}")
                        print("Here are the items you ordered:")
                        print("Selected items: ", selected_items)
                        print("Prices of selected items: ", selected_prices)
                        break

        elif userMenuChoice == 2:
            displayAppetizersMenu()
            order = input("What would you like to order?")
            quantity = int(input("Great! How many of those would you like?"))
            price = calculatePrice(order) * quantity
            if price:
                total_price += price
                tax_amount = tax_rate * total_price
                final_price = total_price + tax_amount
                print(f"Your price so far for {order} is: ${price:.2f}")
                selected_items.append(order)
                selected_prices.append(price)
                continueOrder = input("Would you like to continue ordering? yes/no")
                if continueOrder.lower() == "yes":
                    print("Great! Here are our options for menus again!")

                if continueOrder.lower() == "no":
                    tip_choice = input("Would you like to tip your server today? yes/no")
                    if tip_choice.lower() == "yes":
                        tip_rate = int(input("Great! Please select your tipping options: 10%, 15%, or 20%"))
                        if tip_rate == 10:
                            tip_amount = tip_10 * total_price
                            tip_tax_final_price = total_price + tip_amount + tax_amount
                            print(f"You're final total cost is: ${total_price:.2f}")
                            print(f"Your tax amount is: ${tax_amount:.2f}")
                            print(f"Plus tax, your final price is: ${final_price:.2f}")
                            print(f"Your tip amount is: ${tip_amount:.2f}")
                            print(f"With tax and tip altogether, your official final price is: ${tip_tax_final_price:.2f}")
                            print("Here are the items you ordered:")
                            print("Selected items: ", selected_items)
                            print("Prices of selected items: ", selected_prices)
                            break
                        elif tip_rate == 15:
                            tip_amount = tip_15 * total_price
                            tip_tax_final_price = total_price + tip_amount + tax_amount
                            print(f"You're final total cost is: ${total_price:.2f}")
                            print(f"Your tax amount is: ${tax_amount:.2f}")
                            print(f"Plus tax, your final price is: ${final_price:.2f}")
                            print(f"Your tip amount is: ${tip_amount:.2f}")
                            print(f"With tax and tip altogether, your official final price is: ${tip_tax_final_price:.2f}")
                            print("Here are the items you ordered:")
                            print("Selected items: ", selected_items)
                            print("Prices of selected items: ", selected_prices)
                            break
                        elif tip_rate == 20:
                            tip_amount = tip_20 * total_price
                            tip_tax_final_price = total_price + tip_amount + tax_amount
                            print(f"You're final total cost is: ${total_price:.2f}")
                            print(f"Your tax amount is: ${tax_amount:.2f}")
                            print(f"Plus tax, your final price is: ${final_price:.2f}")
                            print(f"Your tip amount is: ${tip_amount:.2f}")
                            print(f"With tax and tip altogether, your official final price is: ${tip_tax_final_price:.2f}")
                            print("Here are the items you ordered:")
                            print("Selected items: ", selected_items)
                            print("Prices of selected items: ", selected_prices)
                            break
                    elif tip_choice.lower() == "no":
                        print(f"You're final total cost is: ${total_price:.2f}")
                        print(f"Your tax amount is: ${tax_amount:.2f}")
                        print(f"Plus tax, your final price is: ${final_price:.2f}")
                        print("Here are the items you ordered:")
                        print("Selected items: ", selected_items)
                        print("Prices of selected items: ", selected_prices)
                        break

        elif userMenuChoice == 3:
            displayMainCourseMenu()
            order = input("What would you like to order?")
            quantity = int(input("Great! How many of those would you like?"))
            price = calculatePrice(order) * quantity
            if price:
                total_price += price
                tax_amount = tax_rate * total_price
                final_price = total_price + tax_amount
                print(f"Your price so far for {order} is: ${price:.2f}")
                selected_items.append(order)
                selected_prices.append(price)
                continueOrder = input("Would you like to continue ordering? yes/no")
                if continueOrder.lower() == "yes":
                    print("Great! Here are our options for menus again!")

                if continueOrder.lower() == "no":
                    tip_choice = input("Would you like to tip your server today? yes/no")
                    if tip_choice.lower() == "yes":
                        tip_rate = int(input("Great! Please select your tipping options: 10%, 15%, or 20%"))
                        if tip_rate == 10:
                            tip_amount = tip_10 * total_price
                            tip_tax_final_price = total_price + tip_amount + tax_amount
                            print(f"You're final total cost is: ${total_price:.2f}")
                            print(f"Your tax amount is: ${tax_amount:.2f}")
                            print(f"Plus tax, your final price is: ${final_price:.2f}")
                            print(f"Your tip amount is: ${tip_amount:.2f}")
                            print(f"With tax and tip altogether, your official final price is: ${tip_tax_final_price:.2f}")
                            print("Here are the items you ordered:")
                            print("Selected items: ", selected_items)
                            print("Prices of selected items: ", selected_prices)
                            break
                        elif tip_rate == 15:
                            tip_amount = tip_15 * total_price
                            tip_tax_final_price = total_price + tip_amount + tax_amount
                            print(f"You're final total cost is: ${total_price:.2f}")
                            print(f"Your tax amount is: ${tax_amount:.2f}")
                            print(f"Plus tax, your final price is: ${final_price:.2f}")
                            print(f"Your tip amount is: ${tip_amount:.2f}")
                            print(f"With tax and tip altogether, your official final price is: ${tip_tax_final_price:.2f}")
                            print("Here are the items you ordered:")
                            print("Selected items: ", selected_items)
                            print("Prices of selected items: ", selected_prices)
                            break
                        elif tip_rate == 20:
                            tip_amount = tip_20 * total_price
                            tip_tax_final_price = total_price + tip_amount + tax_amount
                            print(f"You're final total cost is: ${total_price:.2f}")
                            print(f"Your tax amount is: ${tax_amount:.2f}")
                            print(f"Plus tax, your final price is: ${final_price:.2f}")
                            print(f"Your tip amount is: ${tip_amount:.2f}")
                            print(f"With tax and tip altogether, your official final price is: ${tip_tax_final_price:.2f}")
                            print("Here are the items you ordered:")
                            print("Selected items: ", selected_items)
                            print("Prices of selected items: ", selected_prices)
                            break
                    elif tip_choice.lower() == "no":
                        print(f"You're final total cost is: ${total_price:.2f}")
                        print(f"Your tax amount is: ${tax_amount:.2f}")
                        print(f"Plus tax, your final price is: ${final_price:.2f}")
                        print("Here are the items you ordered:")
                        print("Selected items: ", selected_items)
                        print("Prices of selected items: ", selected_prices)
                        break

        elif userMenuChoice == 4:
            displayDessertsMenu()
            order = input("What would you like to order?")
            quantity = int(input("Great! How many of those would you like?"))
            price = calculatePrice(order) * quantity
            if price:
                total_price += price
                tax_amount = tax_rate * total_price
                final_price = total_price + tax_amount
                print(f"Your price so far for {order} is: ${price:.2f}")
                selected_items.append(order)
                selected_prices.append(price)
                continueOrder = input("Would you like to continue ordering? yes/no")
                if continueOrder.lower() == "yes":
                    print("Great! Here are our options for menus again!")

                if continueOrder.lower() == "no":
                    tip_choice = input("Would you like to tip your server today? yes/no")
                    if tip_choice.lower() == "yes":
                        tip_rate = int(input("Great! Please select your tipping options: 10%, 15%, or 20%"))
                        if tip_rate == 10:
                            tip_amount = tip_10 * total_price
                            tip_tax_final_price = total_price + tip_amount + tax_amount
                            print(f"You're final total cost is: ${total_price:.2f}")
                            print(f"Your tax amount is: ${tax_amount:.2f}")
                            print(f"Plus tax, your final price is: ${final_price:.2f}")
                            print(f"Your tip amount is: ${tip_amount:.2f}")
                            print(f"With tax and tip altogether, your official final price is: ${tip_tax_final_price:.2f}")
                            print("Here are the items you ordered:")
                            print("Selected items: ", selected_items)
                            print("Prices of selected items: ", selected_prices)
                            break
                        elif tip_rate == 15:
                            tip_amount = tip_15 * total_price
                            tip_tax_final_price = total_price + tip_amount + tax_amount
                            print(f"You're final total cost is: ${total_price:.2f}")
                            print(f"Your tax amount is: ${tax_amount:.2f}")
                            print(f"Plus tax, your final price is: ${final_price:.2f}")
                            print(f"Your tip amount is: ${tip_amount:.2f}")
                            print(f"With tax and tip altogether, your official final price is: ${tip_tax_final_price:.2f}")
                            print("Here are the items you ordered:")
                            print("Selected items: ", selected_items)
                            print("Prices of selected items: ", selected_prices)
                            break
                        elif tip_rate == 20:
                            tip_amount = tip_20 * total_price
                            tip_tax_final_price = total_price + tip_amount + tax_amount
                            print(f"You're final total cost is: ${total_price:.2f}")
                            print(f"Your tax amount is: ${tax_amount:.2f}")
                            print(f"Plus tax, your final price is: ${final_price:.2f}")
                            print(f"Your tip amount is: ${tip_amount:.2f}")
                            print(f"With tax and tip altogether, your official final price is: ${tip_tax_final_price:.2f}")
                            print("Here are the items you ordered:")
                            print("Selected items: ", selected_items)
                            print("Prices of selected items: ", selected_prices)
                            break
                    elif tip_choice.lower() == "no":
                        print(f"You're final total cost is: ${total_price:.2f}")
                        print(f"Your tax amount is: ${tax_amount:.2f}")
                        print(f"Plus tax, your final price is: ${final_price:.2f}")
                        print("Here are the items you ordered:")
                        print("Selected items: ", selected_items)
                        print("Prices of selected items: ", selected_prices)
                        break

        elif userMenuChoice == 5:
            displayDrinksMenu()
            order = input("What would you like to order?")
            quantity = int(input("Great! How many of those would you like?"))
            price = calculatePrice(order) * quantity
            if price:
                total_price += price
                tax_amount = tax_rate * total_price
                final_price = total_price + tax_amount
                print(f"Your price so far for {order} is: ${price:.2f}")
                selected_items.append(order)
                selected_prices.append(price)
                continueOrder = input("Would you like to continue ordering? yes/no")
                if continueOrder.lower() == "yes":
                    print("Great! Here are our options for menus again!")

                if continueOrder.lower() == "no":
                    tip_choice = input("Would you like to tip your server today? yes/no")
                    if tip_choice.lower() == "yes":
                        tip_rate = int(input("Great! Please select your tipping options: 10%, 15%, or 20%"))
                        if tip_rate == 10:
                            tip_amount = tip_10 * total_price
                            tip_tax_final_price = total_price + tip_amount + tax_amount
                            print(f"You're final total cost is: ${total_price:.2f}")
                            print(f"Your tax amount is: ${tax_amount:.2f}")
                            print(f"Plus tax, your final price is: ${final_price:.2f}")
                            print(f"Your tip amount is: ${tip_amount:.2f}")
                            print(f"With tax and tip altogether, your official final price is: ${tip_tax_final_price:.2f}")
                            print("Here are the items you ordered:")
                            print("Selected items: ", selected_items)
                            print("Prices of selected items: ", selected_prices)
                            break
                        elif tip_rate == 15:
                            tip_amount = tip_15 * total_price
                            tip_tax_final_price = total_price + tip_amount + tax_amount
                            print(f"You're final total cost is: ${total_price:.2f}")
                            print(f"Your tax amount is: ${tax_amount:.2f}")
                            print(f"Plus tax, your final price is: ${final_price:.2f}")
                            print(f"Your tip amount is: ${tip_amount:.2f}")
                            print(f"With tax and tip altogether, your official final price is: ${tip_tax_final_price:.2f}")
                            print("Here are the items you ordered:")
                            print("Selected items: ", selected_items)
                            print("Prices of selected items: ", selected_prices)
                            break
                        elif tip_rate == 20:
                            tip_amount = tip_20 * total_price
                            tip_tax_final_price = total_price + tip_amount + tax_amount
                            print(f"You're final total cost is: ${total_price:.2f}")
                            print(f"Your tax amount is: ${tax_amount:.2f}")
                            print(f"Plus tax, your final price is: ${final_price:.2f}")
                            print(f"Your tip amount is: ${tip_amount:.2f}")
                            print(f"With tax and tip altogether, your official final price is: ${tip_tax_final_price:.2f}")
                            print("Here are the items you ordered:")
                            print("Selected items: ", selected_items)
                            print("Prices of selected items: ", selected_prices)
                            break
                    elif tip_choice.lower() == "no":
                        print(f"You're final total cost is: ${total_price:.2f}")
                        print(f"Your tax amount is: ${tax_amount:.2f}")
                        print(f"Plus tax, your final price is: ${final_price:.2f}")
                        print("Here are the items you ordered:")
                        print("Selected items: ", selected_items)
                        print("Prices of selected items: ", selected_prices)
                        break

        elif userMenuChoice == 6:
            displayKidsMenu()
            order = input("What would you like to order?")
            quantity = int(input("Great! How many of those would you like?"))
            price = calculatePrice(order) * quantity
            if price:
                total_price += price
                tax_amount = tax_rate * total_price
                final_price = total_price + tax_amount
                print(f"Your price so far for {order} is: ${price:.2f}")
                selected_items.append(order)
                selected_prices.append(price)
                continueOrder = input("Would you like to continue ordering? yes/no")
                if continueOrder.lower() == "yes":
                    print("Great! Here are our options for menus again!")

                if continueOrder.lower() == "no":
                    tip_choice = input("Would you like to tip your server today? yes/no")
                    if tip_choice.lower() == "yes":
                        tip_rate = int(input("Great! Please select your tipping options: 10%, 15%, or 20%"))
                        if tip_rate == 10:
                            tip_amount = tip_10 * total_price
                            tip_tax_final_price = total_price + tip_amount + tax_amount
                            print(f"You're final total cost is: ${total_price:.2f}")
                            print(f"Your tax amount is: ${tax_amount:.2f}")
                            print(f"Plus tax, your final price is: ${final_price:.2f}")
                            print(f"Your tip amount is: ${tip_amount:.2f}")
                            print(f"With tax and tip altogether, your official final price is: ${tip_tax_final_price:.2f}")
                            print("Here are the items you ordered:")
                            print("Selected items: ", selected_items)
                            print("Prices of selected items: ", selected_prices)
                            break
                        elif tip_rate == 15:
                            tip_amount = tip_15 * total_price
                            tip_tax_final_price = total_price + tip_amount + tax_amount
                            print(f"You're final total cost is: ${total_price:.2f}")
                            print(f"Your tax amount is: ${tax_amount:.2f}")
                            print(f"Plus tax, your final price is: ${final_price:.2f}")
                            print(f"Your tip amount is: ${tip_amount:.2f}")
                            print(f"With tax and tip altogether, your official final price is: ${tip_tax_final_price:.2f}")
                            print("Here are the items you ordered:")
                            print("Selected items: ", selected_items)
                            print("Prices of selected items: ", selected_prices)
                            break
                        elif tip_rate == 20:
                            tip_amount = tip_20 * total_price
                            tip_tax_final_price = total_price + tip_amount + tax_amount
                            print(f"You're final total cost is: ${total_price:.2f}")
                            print(f"Your tax amount is: ${tax_amount:.2f}")
                            print(f"Plus tax, your final price is: ${final_price:.2f}")
                            print(f"Your tip amount is: ${tip_amount:.2f}")
                            print(f"With tax and tip altogether, your official final price is: ${tip_tax_final_price:.2f}")
                            print("Here are the items you ordered:")
                            print("Selected items: ", selected_items)
                            print("Prices of selected items: ", selected_prices)
                            break
                    elif tip_choice.lower() == "no":
                        print(f"You're final total cost is: ${total_price:.2f}")
                        print(f"Your tax amount is: ${tax_amount:.2f}")
                        print(f"Plus tax, your final price is: ${final_price:.2f}")
                        print("Here are the items you ordered:")
                        print("Selected items: ", selected_items)
                        print("Prices of selected items: ", selected_prices)
                        break

        elif userMenuChoice == 7:
            print("Goodbye!")
            break
        else:
            print("not a choice")


if __name__ == "__main__":
    main()









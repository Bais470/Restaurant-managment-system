menu = {
    'Coffee' :80,
    'Salad' :70,
    'Burger' :300,
    'Pizza' :150,
    'Chae' : 70,
    'Chips' :100,
    'Cola drink' :60,
    'Rise': 150,
    'Kebab':160,
    'Bean': 70,
    'Dahl' :50,

}
sweets_menu = {
    'Cake' :170,
    'Ice cream' : 100,
    'Honey cake' :190,
    'Date milk' : 250,
    'Juice' : 120,
    'Tea' : 80,

}
print("Welcome to Tariq Restaurant ")
print(" Coffee :80\n Salad :300\n Pizza :150\n Chae :70\n Chips :100\n Cola drink :60\n Rise :150\n Kebab :160\n Bean :70\n Dahl :50")

order_total = 0
item_1 =input("Enter your order please  ").capitalize()
if item_1 in menu:
    order_total += menu[item_1]
    print(f"Your order {item_1} is accept it ")

else:
    print(f"Please order something else that we can serve you .")

another_order = input("Do you want anything else ? (Yes/No) ").capitalize()

if another_order == "Yes":
    item_2 = input("Wath do you want sir ? ").capitalize()
    if item_2 in menu :
        order_total += menu[item_2]
        print(f"Your order {item_2} is accept it")
    else:
        print(f"Your order {item_2} is not available.") 

third_order = input("Do you want anything more Sir ? (Yes/No) ").capitalize()

if third_order == "Yes":
    item_3 = input("What would do you like to bring ? ").capitalize()
    if item_3 in menu :
        order_total += menu[item_3]
        print(f"Your order {item_3} is also accept it ")
    else:
        print(f"Your order {item_3} is not available. ")

fourth_oder = input("Do you want something sweet sir ? (Yes/No) ").capitalize()

if fourth_oder == "Yes":
    print("Cake :170\nIce cream : 100\nHoney cake :190\nDate milk : 250\nJuice : 120\nTea : 80")
    item_4 = input("Which sweet do you like sir ? ").capitalize()
    if item_4 in sweets_menu :
        order_total +=  sweets_menu[item_4]
        print(f"Your order {item_4} is accept it ")
    else:
        print(f"Your order {item_4} is not avialable please order something else . ")

fifth_order = input("Do you want anything else sir ? (Yes/No) ").capitalize()
if fifth_order == "Yes":
    item_5 = input("What do you want sir ? ").capitalize()
    if item_5 in sweets_menu :
        order_total += sweets_menu[item_5]
        print(f"Your order {item_5} is accpet it sir. ")
    else:
        print(f"Your order {item_5} is not avialabel.  ")

print(f"The tolal balance to pay is {order_total}")   

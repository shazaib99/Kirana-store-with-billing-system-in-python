# we are creating a calculator for kirana store whci adds price of total items you buyed 

    


total = 0 
items = []

while True:
    items_name = input("Enter the name of the product : \n")
    if (items_name.lower() == "q"):
        print(f"Thanks for visiting our shop the total bill is {total}")
        for name , price , quantity in items:
            print(f"{name} x {quantity} = ${name * quantity}")
            print(f"The total bill of all items is {total}")
        break


    price_input = input("Enter the price of the product : \n")
    quantity_input = input("Enter the quantity of item : \n")

    try:
        price = int(price_input)
        quantity = int(quantity_input)
        total = total + (price * quantity)
        items.append((items_name,price,quantity))
        print(f"added {items_name} x {quantity} @ ${price} each = ${price * quantity} \n")
        print(f"The total bill of all the purchased items is {total}")



    except ValueError:
        print("Please enter valid input or Q to quit")










      
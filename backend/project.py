products = [
    ["chocolate cookies", 8],
    ["cheesrcake", 15],
    ["brownies", 12],
    ["ice americano", 16],
    ["iced latte", 17]
]


for i in range(len(products)):
    print(f"{i+1} - {products[i][0]} : {products[i][1]} SAR")


choice = int(input("Enter the number of the product you want: "))


if 1 <= choice <= len(products):
    price = products[choice - 1][1]   
    total = price + (price * 0.15)    

    print(f"Total price including tax: {total:.2f} SAR")
else:
    print("Invalid product number.")

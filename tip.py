food = {
    "pizza": 230,
    "pasta": 120,
    "pancake": 150,
    "burger": 90,
    "maggie": 60
}

print("Food options are:", food)

orders = input("Enter items separated by comma: ").lower().split(",")

total = 0

for item in orders:
    item = item.strip()   # remove extra spaces
    
    if item in food:
        total += food[item]
    else:
        print(item, "is not available")

tip = int(input("Enter tip: "))
total += tip

print("Total amount to pay:", total)
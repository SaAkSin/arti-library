stock = 3
while stock > 0:
    print(stock)
    stock = stock - 2 if stock > 1 else 0
print("남은 수량:", stock)

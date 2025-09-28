price = float(input())

silver = 96
gold = silver // 16
pricesilver = 48
pricegold = (price - (silver * pricesilver)) / gold

print(int(pricegold))

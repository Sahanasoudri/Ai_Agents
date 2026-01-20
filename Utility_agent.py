def utility_function(price, demand, inventory):
    profit = price * demand
    penalty = max(0, demand - inventory) * 50
    return profit - penalty

prices = [90, 100, 110]
demand = 200
inventory = 180

best_price = max(prices, key=lambda p: utility_function(p, demand, inventory))
print("Best price:", best_price)

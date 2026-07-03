items = [ {'number': 1, 'capacity': 4, 'value': 6},  {'number': 2, 'capacity': 8, 'value': 12},  {'number': 3, 'capacity': 3, 'value': 4}, 
         {'number': 4, 'capacity': 5, 'value': 3}, {'number': 5, 'capacity': 9, 'value': 7}, {'number': 6, 'capacity': 2, 'value': 1}, 
         {'number': 7, 'capacity': 3, 'value': 3}, {'number': 8, 'capacity': 1, 'value': 2}, {'number': 9, 'capacity': 5, 'value': 7}, 
         {'number': 10, 'capacity': 2, 'value': 3}, {'number': 11, 'capacity': 4, 'value': 4}, {'number': 12, 'capacity': 2, 'value': 2}, 
         {'number': 13, 'capacity': 7, 'value': 10}, {'number': 14, 'capacity': 10, 'value': 13}, {'number': 15, 'capacity': 3, 'value': 5}, 
         {'number': 16, 'capacity': 13, 'value': 16}, {'number': 17, 'capacity': 11, 'value': 14}, {'number': 18, 'capacity': 8, 'value': 9}]
Capacity = 45

dp = [[0] * (Capacity+1) for _ in range(len(items)+1)] 
for i in range(1, len(items)+1):
    value = items[i-1]["value"]
    capacity = items[i-1]["capacity"]
    for j in range(1, Capacity+1):
        if capacity <= j:
            dp[i][j] = max(dp[i-1][j], dp[i-1][j-capacity] + value)
        else:
            dp[i][j] = dp[i-1][j]

max_price = dp[len(items)][Capacity]
print("合計価格:", max_price)
combination = []
w = Capacity
for i in range(len(items), 0, -1):
    if dp[i][w] != dp[i-1][w]:
        combination.append(items[i-1]['number'])
        w -= items[i-1]['capacity']
print("選ばれた番号：", combination)
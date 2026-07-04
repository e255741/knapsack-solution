import itertools

items = [ {'number': 1, 'capacity': 4, 'value': 6},  {'number': 2, 'capacity': 8, 'value': 12},  {'number': 3, 'capacity': 3, 'value': 4},
            {'number': 4, 'capacity': 5, 'value': 3}, {'number': 5, 'capacity': 9, 'value': 7}, {'number': 6, 'capacity': 2, 'value': 1}, 
            {'number': 7, 'capacity': 3, 'value': 3}, {'number': 8, 'capacity': 1, 'value': 2}, {'number': 9, 'capacity': 5, 'value': 7}, 
            {'number': 10, 'capacity': 2, 'value': 3}, {'number': 11, 'capacity': 4, 'value': 4}, {'number': 12, 'capacity': 2, 'value': 2}, 
            {'number': 13, 'capacity': 7, 'value': 10}, {'number': 14, 'capacity': 10, 'value': 13}, {'number': 15, 'capacity': 3, 'value': 5}, 
            {'number': 16, 'capacity': 13, 'value': 16}, {'number': 17, 'capacity': 11, 'value': 14}, {'number': 18, 'capacity': 8, 'value': 9}]
Capacity = 45


max_size = -1
max_price = -1
combination = []

for i in itertools.product([0, 1], repeat=len(items)):
    total_size = 0
    total_price = 0
    best_combination = []
    over_flag = False
    for i,chosen in enumerate(i):
        if chosen == 1:
            total_size += items[i]['capacity']
            total_price += items[i]['value']
            best_combination.append(items[i]['number'])
        if total_size > Capacity:
            over_flag = True
            break
    if not over_flag and total_price > max_price:
        max_size = total_size
        max_price = total_price
        combination = best_combination
        
print("合計価格:", max_price)
print("選ばれた番号：", combination)
from collections import Counter

def find_min_coins(coins, total_amount):


    coins.sort()

    # створюємо табличку для зберігання результатів обробки підзадач
    table = [total_amount + 1] * (total_amount + 1)

    # шукаємо найменшу кількість монет    
    table[0] = 0
    for amount in range(1, len(table)):
        for coin in coins:
            if coin <= amount:
                # обираємо найменше серед поточного значенння, 
                # динамічного значенння, або значення збереженого в табличці
                table[amount] = min(
                    (table[amount], (amount - coin) + 1, table[amount - coin] + 1)
                )

    exchange = Counter()
    for coin in coins:
        # шукаємо здачу серед доступних монет. cхоже на жадібний підхід, але більш оптимальний
        # через наявність таблички мінімальних кількостей монет. Наприклад, ми знаємо що для
        # здачі 10 або здачі 6, і при наявності монети 5 необіхдно дві монети в обох випадках.
        # таким чином перевіряємо чи підходить монета чи ні
        while total_amount >= coin and table[total_amount] == table[total_amount - coin] + 1:
            exchange[coin] += 1
            total_amount -= coin
    return dict(exchange)


coins = [50, 25, 10, 5, 2, 1] 
change = 1131229
coins2 = [1, 4, 5]
change2 = 12
print(find_min_coins(coins, change))
print(find_min_coins(coins2, change2))
from collections import deque, Counter

def find_coins_greedy(bunch_of_coins, input_sum):

    coins = deque(sorted(bunch_of_coins, reverse=True))

    exchange = Counter()

    while input_sum:
        if input_sum >= coins[0]:
            input_sum -= coins[0]
            exchange[coins[0]] += 1

        else:
            coins.popleft()
            continue

    return dict(exchange)

coins1 = [50, 25, 10, 5, 2, 1]
change1 = 1131229

coins2 = [1, 4, 5]
change2 = 12
print(find_coins_greedy(coins1, change1))
print(find_coins_greedy(coins2, change2))
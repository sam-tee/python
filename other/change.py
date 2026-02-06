def calc_min_coins(denominations: list[int], target: int) -> int:
    coins: list[int] = [target + 1] * (target + 1)
    coins[0] = 0
    for i in range(1, target + 1):
        for coin in denominations:
            if i >= coin:
                coins[i] = min(coins[i], coins[i - coin] + 1)

    return coins[target] if coins[target] != target + 1 else -1


def test_change(func) -> bool:
    """
    Function to test min coins function. returns boolean based on if func works
    """
    denoms = [2, 5, 10, 20, 50]
    coins = {1: -1, 2: 1, 22: 2, 27: 3}
    for i in coins:
        if func(denoms, i) != coins[i]:
            return False
    return True


if __name__ == "__main__":
    denoms = [2, 5, 10, 20, 50]
    print(calc_min_coins(denoms, 2))
    print(test_change(calc_min_coins))

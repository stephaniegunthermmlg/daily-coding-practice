"""Day 21: best time to buy and sell stock."""


def max_profit(prices):
    """Return the best profit from one buy followed by one later sell."""
    lowest = None
    best = 0
    for price in prices:
        if lowest is None or price < lowest:
            lowest = price
        elif price - lowest > best:
            best = price - lowest
    return best


if __name__ == "__main__":
    assert max_profit([]) == 0
    assert max_profit([5]) == 0
    assert max_profit([7, 1, 5, 3, 6, 4]) == 5
    assert max_profit([7, 6, 4, 3, 1]) == 0
    assert max_profit([2, 4, 1]) == 2
    print("best_time_to_buy_and_sell_stock: all tests passed")

def gift_pair(prices, card):
    sorted_prices = sorted(prices)
    left = 0
    right = len(sorted_prices) - 1
    while left < right:
        total_price = sorted_prices[right] + sorted_prices[left]
        if total_price == card:
            return (sorted_prices[left], sorted_prices[right])
        elif total_price < card:
            left += 1
        else:
            right -= 1
    return None    
    


# tests
prices = [5, 12, 18, 25, 30, 41]

assert gift_pair(prices, 30) == (5, 25)
assert gift_pair(prices, 53) == (12, 41)
assert gift_pair(prices, 100) is None
assert gift_pair([10], 10) is None
assert gift_pair([], 20) is None
print("all tests pass")
def big_sales(sales, minimum):
    count = 0
    for sale in sales:
        if sale >= minimum:
            count += 1
    return count           
    

# tests
today = [12, 45, 8, 30, 25, 60]

assert big_sales(today, 25) == 4
assert big_sales(today, 50) == 1
assert big_sales(today, 100) == 0
assert big_sales([], 10) == 0
print("all tests pass")
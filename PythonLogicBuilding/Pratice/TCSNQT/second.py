
arr=list(map(int, input().split()))

def max_profit(prices):
    if not prices or len(prices) <2:
        return 0 # No profit possible 
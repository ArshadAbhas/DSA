def bits(x):
    dp = [0] * (x + 1)
    offset = 1
    for i in range(1,x + 1):
        if offset * 2 == i:
            offset = i
        dp[i] = 1 + dp[i - offset]
    print(dp)
bits(8)
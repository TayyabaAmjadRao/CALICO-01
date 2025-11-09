# 1. Start
# 2. If N == 0, output
#       haha good one
# 3. If N > 180, output
#      canceled
# 4.Otherwise (0 < N ≤ 180)
#     Count how many 10-minute blocks there are in N.
#     count = N // 10
#     Repeat "berkeley" that many times and add "time" at the end.
#     output = "berkeley" * count + "time"
# 5. Done


T = int(input())
for _ in range(T):
    N = int(input())
    if N == 0:
        print("haha good one")
    elif N > 180:
        print("canceled")
    else:
        print("berkeley" * (N // 10) + "time")


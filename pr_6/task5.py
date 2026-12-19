x1 = int(input())
y1 = int(input())
x2 = int(input())
y2 = int(input())

different = x1 != x2 or y1 != y2
reachable = x1 == x2 or y1 == y2 or abs(x1 - x2) == abs(y1 - y2)
if different and reachable:
    print("YES")
else:
    print("NO")

import math
degrees = float(input())
angle = math.radians(degrees)
print(math.sin(angle) - math.cos(angle) - math.tan(angle) ** 2)

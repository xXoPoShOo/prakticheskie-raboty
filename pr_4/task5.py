minutes = int(input())
hours, remainder = divmod(minutes, 60)
print(f"{minutes} минуты - это {hours} час {remainder} минут.")

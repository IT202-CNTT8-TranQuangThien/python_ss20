number = [6, 7, 1, 55, 12, 9877,22, 56]
sum = 0
for value in number:
    if value % 2 == 0:
        sum += value
    else:
        sum -= value

print(sum)

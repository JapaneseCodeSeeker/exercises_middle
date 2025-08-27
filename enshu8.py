#入力された自然数の正の約数を全てprint
number = int(input("自然数を入力して下さい"))
divisor =[]

for i in range(1, number + 1):
    if number % i == 0:
        divisor.append(i)

print(divisor)
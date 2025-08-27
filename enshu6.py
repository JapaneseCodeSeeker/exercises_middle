#List内に含まれるaの数とAの数を合計してprintして下さい
List=["Apple", "Beautiful", "Teacher", "Lion", "Ocean", "Student", "Computer", "Amazon", "Python", "Phone"]
count_a = 0
count_A = 0

for list in List:
    for word in list:
        if "a" in word:
            count_a += 1
        if "A" in word:
            count_A += 1

print(f"aの数の合計は{count_a}個です。Aの数の合計は{count_A}個です。")
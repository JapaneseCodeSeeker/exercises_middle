#Liat＿Aのいずれかの要素１つとList_Bのいずれかの要素１つを掛け合わせて値のうち、最大となるものを調べてprint

List_A=[9, -31, 42, -72, 53, -4, -89, 3, -10, -4, 79, -82, -12, 69, 76]
List_B=[-14, -95, -26, -13, 54, -24, 53, 36, -57, -82, 99, 36, -60, 69, 58]

MAX_in = 0
MAX = 0
remember_A = 0
remember_B = 0

#for i in range(len(List_A)):
   # List_C.append(int(List_A[i]+List_B[i]))

for i in range(len(List_A)):
    for i in range(len(List_B)):
        MAX_in = List_A[i] * List_B[i]

        if i == 0:
            MAX = MAX_in

        if MAX_in > MAX:
            MAX = MAX_in
            remember_A = List_A[i]
            remember_B = List_B[i]

print(f"掛け合わせた最大は　List_Aの{remember_A}とList_Bの{remember_B}を掛けた値{MAX}です。")


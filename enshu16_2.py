#Liat＿Aのいずれかの要素１つとList_Bのいずれかの要素１つを掛け合わせて値のうち、最大となるものを調べてprint

List_A=[9, -31, 42, -72, 53, -4, -89, 3, -10, -4, 79, -82, -12, 69, 76]
List_B=[-14, -95, -26, -13, 54, -24, 53, 36, -57, -82, 99, 36, -60, 69, 58]

kake_list = []
for i in List_A:
    for j in List_B:
        kake_list.append(i * j)

print(max(kake_list))
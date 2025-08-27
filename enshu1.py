#List_AとList＿Bを足し合わせたList_Cを作成しプリント
List_A=[26, 12, 11, 100, 77]
List_B=[50, 56, 49, 17, 14]
List_C=[]

for i in range(len(List_A)):
    List_C.append(int(List_A[i]+List_B[i]))

print(List_C)




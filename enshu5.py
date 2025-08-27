#List1から重複した要素を削除したList2をさくせいしprint
List1=[18, 21, 24, 32, 44, 50, 18, 7, 32, 4]
List2 =[]

for list in List1:
    if list in List2:
        continue
    else:
        List2.append(list)

print(List2)
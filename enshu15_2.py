#list内の「９の倍数以外を足し合わせた値」を変数var1に、
#「９の倍数を全て掛け合わせた値」を変数var2に代入し、それらの変数をprintして下さい。
#ただし、list内に9の倍数以外の数が存在しない場合は、var1”該当なし”という文字列を代入
#list内に９の倍数が存在しない場合は、var2に”該当なし”という文字列を代入

List=[31, 19, 41, 45, 73, 19, 63, 93, 33, 72, 38, 84, 8, 42, 91, 77, 42, 94, 3, 46]

list1 = []
list2 = []
for i in List:
    if i %9!= 0:
        list1.append(i)
    else:
        list2.append(i)

if len(list1) == 0:
    var1="該当なし"
else:
    var1 = sum(list1)

if len(list2) == 0:
    var2 = "該当なし"
else:
    var2 = 1
    for j in list2:
        var2 *= j

print(f"var1:{var1}")
print(f"var2:{var2}")


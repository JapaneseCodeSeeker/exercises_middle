#１から300までの整数のうち「奇数かつ７の倍数」を含んだlist_aを作成しなさい。
#list_aの要素をランダムに並び替えてlist_bを作成し、printしなさい
import random

list_a = []
for i in range(1,301):
    if not(i % 2 == 0) and i % 7 == 0:
        list_a.append(i)

# リストをコピーしてからシャッフル
list_b = list_a.copy()
random.shuffle(list_b)

print(f"list_a:{list_a}")
print(f"list_b:{list_b}")
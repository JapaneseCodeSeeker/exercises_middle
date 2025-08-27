#enshu17.pyの別解

List = [52, 77, 24, 3, 31, 60, 86, 90, 35, 87, 55, 9, 79, 45, 73, 75, 30, 70, 59, 19]

# 1. リストをソートする
List.sort()
# ソート後: [3, 9, 19, 24, 30, 31, 35, 45, 52, 55, 59, 60, 70, 73, 75, 77, 79, 86, 87, 90]

# 2. 最小の差を初期化
min_diff = float('inf')
# 最小の差を持つペアを格納するリスト
min_diff_pairs = []

# 3. ソートされたリストの隣り合う要素の差を調べる
for i in range(len(List) - 1):
    num1 = List[i]
    num2 = List[i + 1]
    diff = num2 - num1

    if diff < min_diff:
        min_diff = diff
        min_diff_pairs = [(num1, num2)]
    elif diff == min_diff:
        min_diff_pairs.append((num1, num2))

# 4. 最小の差を持つペアの中から、和が最小となるものを選ぶ
if len(min_diff_pairs) > 1:
    min_sum = float('inf')
    result_pair = (None, None)
    for pair in min_diff_pairs:
        current_sum = pair[0] + pair[1]
        if current_sum < min_sum:
            min_sum = current_sum
            result_pair = pair
else:
    result_pair = min_diff_pairs[0]

print(f"該当する2つの数値: {result_pair[0]} と {result_pair[1]}")
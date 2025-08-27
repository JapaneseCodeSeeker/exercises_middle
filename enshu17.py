#20個の自然数を含むListの中から２つの数値を選んだ時、その差が最小となる組み合わせを調べる
#ただし、複数の組み合わせが該当する場合は、その２つの数値の和が最も小さくなる組合せを選ぶ
#上記に該当する２つの数値をprintして下さい。

List=[52, 77, 24, 3, 31, 60, 86, 90, 35, 87, 55, 9, 79, 45, 73, 75, 30, 70, 59, 19]

# 最小の差と、最小の和を持つペアを格納する変数
min_diff = float('inf')
min_sum = float('inf')
result_pair = (None, None)
all_min_diff_pairs = []

# すべての組み合わせを二重ループで調べる
for i in range(len(List)):
    for j in range(i + 1, len(List)):
        num1 = List[i]
        num2 = List[j]

        # 差の計算
        diff = abs(num1 - num2)
        
        # 和の計算
        current_sum = num1 + num2

        # 最小の差を更新する場合
        if diff < min_diff:
            min_diff = diff
            # 最小の差が更新されたので、これまでのペアリストをクリア
            all_min_diff_pairs = [(num1, num2)]
            min_sum = current_sum
            result_pair = (num1, num2)

        # 最小の差が同じ場合
        elif diff == min_diff:
            # 差が同じでも和が小さい場合、最終結果を更新
            if current_sum < min_sum:
                min_sum = current_sum
                result_pair = (num1, num2)
            
            # 差が同じペアをすべてリストに格納（最終結果の確認用）
            all_min_diff_pairs.append((num1, num2))

print(f"最小の差を持つペア: {result_pair[0]} と {result_pair[1]}")
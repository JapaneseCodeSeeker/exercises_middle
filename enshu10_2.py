#enshu10.pyの別回答
import re

file_list = ["見積もり書_20230601_A.xlsx", "見積もり書_20231210_B.xlsx", "請求書_20230405.xlsx", "請求書_20231020.xlsx"]
file_date_list = []

for filename in file_list:
    #\dは、「任意の1桁の数字」を表す,{8}は「ちょうど8回繰り返される」ことを示します。
    match = re.search(r'\d{8}', filename)  # 8桁の数字を探す、
    if match:
        #  ✖file_date_list.append(match) 
#例えるなら、宝探しで宝箱（matchオブジェクト）を見つけたとき、宝箱そのものを持ち帰る（append(match)）のではなく、宝箱の中に入っている宝物（"20250822"という文字列）だけを取り出す（group()）ようなものです。
        file_date_list.append(match.group())  # 見つかった8桁を追加

# 出力
for date in file_date_list:
    print(date)

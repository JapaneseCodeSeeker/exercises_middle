#file_listの各要素から年月日（yyyymmddの8桁）部分を抽出して順番にprintする
file_list = ["見積もり書_20230601_A.xlsx", "見積もり書_20231210_B.xlsx", "請求書_20230405.xlsx", "請求書_20231020.xlsx"]
file_date_list = []

for filename in file_list:
    digits = ''
    for char in filename:
        #もし変数 char が数字であるならば
        if char.isdigit():
            digits += char
            if len(digits) == 8:
                file_date_list.append(digits)
                break  # 最初の8桁だけ取り出して終わる
        else:
            digits = ''  # 数字の連続が途切れたらリセット

# 出力
for date in file_date_list:
    print(date)


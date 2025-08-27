#enshu14.pyの別解
import datetime

# 曜日を数字と漢字でマッピングする辞書を作成
weekday_kanji = {
    0: "日",
    1: "月",
    2: "火",
    3: "水",
    4: "木",
    5: "金",
    6: "土"
}

# ユーザーに日付を入力してもらう
my_date = input("好きな日付を「yyyy/mm/dd」で入力してください: ")

try:
    # 入力された文字列を日付に変換
    in_date = datetime.datetime.strptime(my_date, "%Y/%m/%d")

    # 1234日という時間の間隔を作成
    before_time_delta = datetime.timedelta(days=1234)

    # 入力された日付から1234日"前"を計算
    before_time = in_date - before_time_delta
    
    # 曜日を数字で取得 (0=日曜日, 1=月曜日...)
    weekday_number = int(before_time.strftime("%w"))
    
    # 辞書を使って漢字を取得し、出力
    print(weekday_kanji[weekday_number])

except ValueError:
    print("エラー: 日付の形式が正しくありません。")
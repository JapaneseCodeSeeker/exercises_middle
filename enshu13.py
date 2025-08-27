#現在日時から10000分後の日時を「yyyy/mm/dd HH:MM:SS」でprintして下さい。
import datetime

#現在の時刻取得
now = datetime.datetime.now()

#100分という時間の間隔を作成
future_time_delta = datetime.timedelta(minutes=10000)

#現在の時刻と時間間隔を足す
future_time = now + future_time_delta

#日付のフォーマットを整える
formatted_date = future_time.strftime("%Y/%m/%d %H:%M:%S")

print(formatted_date)
#inputされた日付（yyyy/mm/dd)の１２３４日前の曜日を漢字一文字でprintして下さい
import datetime

#ユーザーに日付を入力してもらう
my_date = input("好きな日付を「yyyy/mm/dd」で入力してください")

#入力された文字列を日付変換
in_date = datetime.datetime.strptime(my_date,"%Y/%m/%d")

#1234日という時間の間隔を作成
before_time_delta = datetime.timedelta(days=1234)

#現在の時刻と時間間隔を引く
before_time = in_date + before_time_delta

week_list =["月","火","水","木","金","土","日"]

print(week_list[before_time.weekday()])
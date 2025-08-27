#inputで入力された日付（年/月/日）の月と日を2桁表記でprintする。
Day = input("年/月/日の形で日付を入力して下さい")

year, month, day = Day.split("/")

print(f"{year}/{month.zfill(2)}/{day.zfill(2)}")


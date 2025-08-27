#enshu7.pyの別の書き方
my_word = input("ひらがなの単語や文章を入力して下さい: ")
if my_word == my_word[::-1]:
    print("はい")
else:
    print("いいえ")

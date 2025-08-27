#入力した文が回文のときは「はい」それ以外は「いいえ」を表示
my_word = list(input("ひらがなの単語や文章を入力して下さい:"))
reversed_my_word =[]
n = len(my_word)
for i in range(-1,-n-1,-1):
    reversed_my_word.append(my_word[i])

if my_word == reversed_my_word:
    print("はい")
else:
    print("いいえ")
    

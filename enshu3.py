#input関数を使って単語を入力し、a or bの場合yes、含まない場合no、両方含む場合bothとprintして下さい。
my_word = input(str("英単語を入力して下さい"))

if "a" in  my_word  and "b" in  my_word:
    print("both")
elif "a" in  my_word  or "b" in  my_word:
    print("yes")
else:
    print("no")


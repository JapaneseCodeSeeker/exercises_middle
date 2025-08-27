#textの中の冠詞aをtheに変更したうえでprint
text = "Python is a versatile, high-level, interpreted language known for simple syntax, object-oriented programming, a large standard library, and applications in various fields, with a strong developer community and easy-to-read code."

words = text.split()  # 単語に分割
new_words = []

for word in words:
    # 単語が 'a' であれば 'the' に置き換える（句読点なし）
    if word == "a":
        new_words.append("the")
    # 単語が 'a,' や 'a.' などの場合に備えて処理する
    #word.startswith("a") 意味: 単語（word）が 'a'で始まる かどうか。
    #not word[1].isalpha()  意味: 単語の2文字目がアルファベットではないかどうか。
    elif word.startswith("a") and len(word) > 1 and not word[1].isalpha():
        new_words.append("the" + word[1:])
    else:
        new_words.append(word)

# 結果を再構築して出力
new_text = " ".join(new_words)
print(new_text)

#textを逆順に並び変えた文字列text2をprint
text="あいうえおかきくけこ"
text2=[]
for i in range(-1,-11,-1):
    text2.append(text[i])

print(text2)
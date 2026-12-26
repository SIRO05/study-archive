matn = input("Matinni kiriting: ")

words = matn.split()
number_words = len(words)

if number_words > 0:
    longest_word = max(words, key=len)
    number_letters = len(longest_word)

print(f"\nSo'zlar soni: {number_words}\nEng uzun so'z: {longest_word} ({number_letters} ta harf)")
def is_palindrom(word):
    clean_word = word.lower()
    back_word = ''
    for letter in clean_word:
        back_word = letter + back_word
    return back_word == clean_word

word = input("So'zni kiriting: ")
print(is_palindrom(word))

# Total words:
# Total characters:
# Vowel count:
# Most common word:
user_sentence = input("Insert Sentence: ")
total_words = (user_sentence.lower().split())
def vowel_counter(user_sentence):
    vowels = 'aeiou'
    vowel_count = 0
    for i in user_sentence.lower():
        if i in vowels:
            vowel_count += 1
    return vowel_count
def common_word(total_words):
    common_words = {}
    for word in total_words:
        if word in common_words:
            common_words[word] += 1
        else:
            common_words[word] = 1
    return max(common_words, key=common_words.get)
def amount_used(total_words):
    common_words = {}
    for word in total_words:
        if word in common_words:
            common_words[word] += 1
        else:
            common_words[word] = 1
    return max(common_words.values())


def word_counter():
    print(total_words)
    print(f"Total Characters: {len(user_sentence)}")
    print(f"Total Words: {len(total_words)}")
    print(f"Total Vowels: {vowel_counter(user_sentence)}")
    print(f"The Most Used Word Is {common_word(total_words)} And Was Used {amount_used(total_words)} times")


word_counter()

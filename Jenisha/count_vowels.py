sentence="The quick brown fox jumps over"
vowel_count=0
for letter in sentence:
    if letter in"aeiou":
        vowel_count+=1
print("Vowels count:",vowel_count)
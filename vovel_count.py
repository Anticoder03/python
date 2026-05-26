vowels = ['a', 'e', 'i', 'o', 'u']
word = input("Enter a word: ")

count = {vowel: 0 for vowel in vowels}

print(count)

for letter in word:
    if letter in vowels:
        count[letter] += 1

for v, n in count.items():
    if n > 0:
        print(f"The number of {v} in the word is: {n}")
vovels = ['a', 'e', 'i', 'o', 'u']
word = input("Enter a word: ")
count = 0
for letter in word:
    if letter in vovels:
        count += 1
print("The number of vovels in the word is:", count)

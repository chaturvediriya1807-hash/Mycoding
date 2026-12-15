word = "python"
reversed_word = ""

for i in word:
    reversed_word = i + reversed_word

if word == reversed_word:
    print("Palindrome")
else:
    print("Not Palindrome")

print("Reversed:", reversed_word)
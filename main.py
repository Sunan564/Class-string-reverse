class StringReverser:
    def __init__(self, text):
        self.text = text

    def reverse_words(self):
        # Split by spaces, reverse, then join back
        words = self.text.split()
        reversed_words = words[::-1]
        return " ".join(reversed_words)


# Example usage
sentence = "Python class to reverse string word by word"
reverser = StringReverser(sentence)

print("Original String:", sentence)
print("Reversed String:", reverser.reverse_words())

from nltk.stem import PorterStemmer

ps = PorterStemmer()

words = ["running", "studies", "playing", "happiness", "cats"]

for word in words:
    print(word, "->", ps.stem(word))

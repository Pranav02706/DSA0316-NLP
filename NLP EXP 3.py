import nltk
from nltk.tokenize import word_tokenize
text = "The cats are playing in the garden"
tokens = word_tokenize(text)
tags = pos_tag(tokens)
print("Tokens:", tokens)
print("POS Tags:", tags)

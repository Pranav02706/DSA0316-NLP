import random
text = "natural language processing is fun and natural language models generate text"
words = text.split()
bigram = {words[i]: [] for i in range(len(words)-1)}
for i in range(len(words)-1):
    bigram[words[i]].append(words[i+1])
s = "natural"
for _ in range(6): s += " " + random.choice(bigram.get(s.split()[-1], [""]))
print(s)

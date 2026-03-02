train = [("The","DT"),("dog","NN"),("runs","VB")]
model = {w:t for w,t in train}
def tagger(sent):
    return [(w, model.get(w,"NN")) for w in sent.split()]
sentence = "The dog runs"
print(tagger(sentence))

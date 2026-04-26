from collections import Counter
text = "meeting OF meeting project discussion project"
words = text.lower().split()
count = Counter(words)
print(count)
stopwords = ['the', 'and', 'to', 'of']
clean_words = [w for w in words if w not in stopwords]
print(Counter(clean_words))
import math
docs = [
    "meeting project meeting",
    "project discussion",
    "discussion meeting"
]
tf = [Counter(doc.split()) for doc in docs]
all_words = set(w for doc in docs for w in doc.split())
idf = {}
N = len(docs)
for word in all_words:
    count = sum(1 for doc in docs if word in doc)
    idf[word] = math.log(N / (1 + count))
print(idf)
import pylab

t = open('text.txt', 'r', encoding='utf-8')
text = t.read().lower()
t.close()

letters = 'abcdefghijklmnopqrstuvwxyz'
x = []
y = []
for i in range(26):
    x.append(i)
    y.append(text.count(letters[i]))

pylab.bar(x, y)
pylab.xticks(x, list(letters))
pylab.show()

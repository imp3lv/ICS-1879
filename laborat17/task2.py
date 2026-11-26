import pandas as pd

f = open('text.txt', 'r')
spisok = []
for line in f:
    spisok.append(int(line))
f.close()
print(spisok)

unique = []
for x in spisok:
    if x not in unique:
        unique.append(x)

m = pd.Series(unique)
print(m)

m.to_csv('result.txt', index=False, header=False)

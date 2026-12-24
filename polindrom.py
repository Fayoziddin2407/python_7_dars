def polindrom(s):
    s=s.lower()
    return s==s[::-1]

print(polindrom("kiyik"))
print(polindrom("kitob"))
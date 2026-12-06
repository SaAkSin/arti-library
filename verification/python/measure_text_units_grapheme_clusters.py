from unicodedata import iter_graphemes

text = "A한😀e\u0301"
print(len(list(iter_graphemes(text))))

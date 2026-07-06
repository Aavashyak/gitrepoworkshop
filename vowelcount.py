sentence = "the quick brown fox the lazy dog the end"
words = sentence.split()

most_common = max(set(words), key=words.count)
print(f"'{most_common}' appears {words.count(most_common)} times")

#Problem 1 

def word_count(text):
    counts = {}
    for word in text.split():
        word = word.lower()
        counts[word] = counts.get(word, 0) + 1
    return counts

#Problem 3 

import re

def find_phone_numbers(text):
    return re.findall(r"(?<!\d)\d{3}-\d{3}-\d{4}(?!\d)", text)

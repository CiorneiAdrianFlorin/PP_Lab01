import string
import re

def read_file(filename):
    with open(filename, 'r') as f:
        return f.read()

def remove_punctuation(text):
    return text.translate(str.maketrans('', '', string.punctuation))

def to_lowercase(text):
    return text.lower()

def remove_extra_spaces(text):
    return re.sub(r' +', ' ', text).strip()

text = read_file("input.txt")
print("=== Text original ===")
print(text)

text = remove_punctuation(text)
print("=== Fara punctuatie ===")
print(text)

text = to_lowercase(text)
print("=== Lowercase ===")
print(text)

text = remove_extra_spaces(text)
print("=== Fara spatii multiple ===")
print(text)

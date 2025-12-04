import nltk
from nltk.tokenize import word_tokenize
from nltk.util import ngrams

from nltk.tokenize import word_tokenize

sample_text = 'I love programming!'
tokens = word_tokenize(sample_text)

print('Tokens:', tokens)
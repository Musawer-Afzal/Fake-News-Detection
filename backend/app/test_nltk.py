import nltk

nltk.download("punkt")
nltk.download("punkt_tab")
nltk.download("stopwords")
nltk.download("wordnet")

from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
from nltk.corpus import stopwords

print(word_tokenize("This is a test."))
print(stopwords.words("english")[:10])
print(WordNetLemmatizer().lemmatize("running"))
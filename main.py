
import nltk
import re
import string

# Download resources (only first time)
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('omw-1.4')

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer

# === 1. Input Self-Introduction Text (≈50 words + diverse characters)
text = """Hello! My name is Phuong An (a.k.a PAN_20). I'm 20 years old and studying English at HUFLIT University.
You can contact me via email: phuong.an20@example.com! I enjoy coding, music, and learning NLP :D """

print("===== INPUT TEXT =====")
print(text)

# === 2. Tokenization
tokens = word_tokenize(text)
print("\n===== TOKENIZATION =====")
print(tokens)

# === 3. Lowercasing
tokens = [t.lower() for t in tokens]
print("\n===== LOWERCASE =====")
print(tokens)

# === 4. Stopword Removal
stop_words = set(stopwords.words('english'))
filtered = [t for t in tokens if t not in stop_words]
print("\n===== STOPWORD REMOVAL =====")
print(filtered)

# === 5. Punctuation Removal
filtered = [t for t in filtered if t not in string.punctuation]
print("\n===== PUNCTUATION REMOVAL =====")
print(filtered)

# === 6. Stemming
ps = PorterStemmer()
stemmed = [ps.stem(t) for t in filtered]
print("\n===== STEMMING =====")
print(stemmed)

# === 7. Lemmatization
lemmatizer = WordNetLemmatizer()
lemmatized = [lemmatizer.lemmatize(t) for t in filtered]
print("\n===== LEMMATIZATION =====")
print(lemmatized)

# === 8. Text Normalization (example: removing special chars)
normalized = re.sub(r"[^a-zA-Z0-9\s]", "", text)
print("\n===== NORMALIZATION =====")
print(normalized)

# === 9. Regex Extraction (Name, Age, Email)
name = re.findall(r"my name is ([A-Za-z ]+)", text, re.I)
age = re.findall(r"(\d+)\syears?\sold", text)
email = re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text)

print("\n===== REGEX EXTRACTION =====")
print("Name:", name[0] if name else "Not found")
print("Age:", age[0] if age else "Not found")
print("Email:", email[0] if email else "Not found")

import nltk
import re
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer
from nltk.tokenize import word_tokenize
import string

nltk.download("punkt")
nltk.download("stopwords")
nltk.download("wordnet")

# 1. Input text
text = '''Hello! My name is John_Doe, I'm 23 years old, and my email is John.Doe23@example.com.
I love Python, AI, and enjoy challenges @work! :)'''

print("Original Text:", text)

# 2. Tokenization
tokens = word_tokenize(text)
print("Tokens:", tokens)

# 3. Lowercasing
tokens = [t.lower() for t in tokens]

# 4. Stopword Removal
stop_words = set(stopwords.words("english"))
tokens = [t for t in tokens if t not in stop_words]

# 5. Remove punctuation
tokens = [t for t in tokens if t not in string.punctuation]

# 6. Stemming
stemmer = PorterStemmer()
stems = [stemmer.stem(t) for t in tokens]

# 7. Lemmatization
lemmatizer = WordNetLemmatizer()
lemmas = [lemmatizer.lemmatize(t) for t in tokens]

print("After Processing:", lemmas)

# 8. Regex extraction
name = re.search(r"name\s+is\s+([A-Za-z_]+)", text)
age = re.search(r"(\d{1,2})\s+years\s+old", text)
email = re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text)

print("Extracted Name:", name.group(1) if name else None)
print("Extracted Age:", age.group(1) if age else None)
print("Extracted Email:", email.group(0) if email else None)

import nltk
import re
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer
from nltk.tokenize import word_tokenize
import string

nltk.download("punkt")
nltk.download("stopwords")
nltk.download("wordnet")

# 1. Input text
text = '''Hello! My name is John_Doe, I'm 23 years old, and my email is John.Doe23@example.com.
I love Python, AI, and enjoy challenges @work! :)'''

print("Original Text:", text)

# 2. Tokenization
tokens = word_tokenize(text)
print("Tokens:", tokens)

# 3. Lowercasing
tokens = [t.lower() for t in tokens]

# 4. Stopword Removal
stop_words = set(stopwords.words("english"))
tokens = [t for t in tokens if t not in stop_words]

# 5. Remove punctuation
tokens = [t for t in tokens if t not in string.punctuation]

# 6. Stemming
stemmer = PorterStemmer()
stems = [stemmer.stem(t) for t in tokens]

# 7. Lemmatization
lemmatizer = WordNetLemmatizer()
lemmas = [lemmatizer.lemmatize(t) for t in tokens]

print("After Processing:", lemmas)

# 8. Regex extraction
name = re.search(r"name\s+is\s+([A-Za-z_]+)", text)
age = re.search(r"(\d{1,2})\s+years\s+old", text)
email = re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text)

print("Extracted Name:", name.group(1) if name else None)
print("Extracted Age:", age.group(1) if age else None)
print("Extracted Email:", email.group(0) if email else None)

"""
Offline Roman Urdu -> Urdu transliteration.
No internet, no heavy ML libraries. Two layers:
1. A dictionary of common Roman Urdu words (most accurate)
2. A rule-based phonetic fallback for words not in the dictionary
"""

# Layer 1: Common word dictionary (extend this over time for better accuracy)
COMMON_WORDS = {
    "ap": "آپ", "aap": "آپ", "tum": "تم", "main": "میں", "mein": "میں",
    "hum": "ہم", "wo": "وہ", "woh": "وہ", "ye": "یہ", "yeh": "یہ",
    "kaisay": "کیسے", "kaise": "کیسے", "hain": "ہیں", "hai": "ہے",
    "ho": "ہو", "kya": "کیا", "kyun": "کیوں", "kahan": "کہاں",
    "kab": "کب", "kaun": "کون", "kitna": "کتنا", "acha": "اچھا",
    "accha": "اچھا", "theek": "ٹھیک", "shukriya": "شکریہ",
    "nahi": "نہیں", "nahin": "نہیں", "haan": "ہاں", "ji": "جی",
    "aur": "اور", "ka": "کا", "ki": "کی", "ke": "کے", "ko": "کو",
    "se": "سے", "mera": "میرا", "meri": "میری", "tera": "تیرا",
    "us": "اس", "is": "اس", "wahan": "وہاں", "yahan": "یہاں",
    "abhi": "ابھی", "phir": "پھر", "bhi": "بھی", "sab": "سب",
    "koi": "کوئی", "kuch": "کچھ", "bahut": "بہت", "bohat": "بہت",
    "din": "دن", "raat": "رات", "ghar": "گھر", "pani": "پانی",
    "khana": "کھانا", "dost": "دوست", "shukar": "شکر",
    "salam": "سلام", "khuda": "خدا", "hafiz": "حافظ",
    "mausam": "موسم", "khushgawar": "خوشگوار", "aaj": "آج",
    "kal": "کل", "school": "اسکول", "kaam": "کام", "waqt": "وقت",
    "log": "لوگ", "aadmi": "آدمی", "aurat": "عورت", "bacha": "بچہ",
    "zindagi": "زندگی", "pyar": "پیار", "mohabbat": "محبت",
    "dil": "دل", "khushi": "خوشی", "gham": "غم", "dua": "دعا",
}

# Layer 2: Phonetic rules, longest patterns first (order matters)
PHONETIC_RULES = [
    ("kh", "کھ"), ("gh", "غ"), ("ch", "چ"), ("sh", "ش"),
    ("th", "تھ"), ("dh", "دھ"), ("ph", "پھ"), ("bh", "بھ"),
    ("aa", "ا"), ("ee", "ی"), ("oo", "و"),
    ("a", "ا"), ("b", "ب"), ("c", "ک"), ("d", "د"), ("e", "ے"),
    ("f", "ف"), ("g", "گ"), ("h", "ہ"), ("i", "ی"), ("j", "ج"),
    ("k", "ک"), ("l", "ل"), ("m", "م"), ("n", "ن"), ("o", "و"),
    ("p", "پ"), ("q", "ق"), ("r", "ر"), ("s", "س"), ("t", "ت"),
    ("u", "و"), ("v", "و"), ("w", "و"), ("x", "کس"), ("y", "ی"),
    ("z", "ز"),
]


def _transliterate_word(word):
    """Fallback: convert a single Roman word to Urdu using phonetic rules."""
    result = ""
    i = 0
    lower = word.lower()
    while i < len(lower):
        matched = False
        for pattern, urdu_char in PHONETIC_RULES:
            if lower[i:i + len(pattern)] == pattern:
                result += urdu_char
                i += len(pattern)
                matched = True
                break
        if not matched:
            i += 1  # skip unknown character
    return result


def roman_to_urdu(text):
    """Convert Roman Urdu text to Urdu script, fully offline."""
    words = text.split()
    converted = []
    for word in words:
        clean_word = word.strip(".,!?").lower()
        punctuation = word[len(clean_word):] if word.lower().startswith(clean_word) else ""

        if clean_word in COMMON_WORDS:
            converted.append(COMMON_WORDS[clean_word] + punctuation)
        else:
            converted.append(_transliterate_word(clean_word) + punctuation)

    return " ".join(converted)


if __name__ == "__main__":
    # Quick test
    samples = [
        "ap kaisay hain",
        "aaj mausam bohat khushgawar hai",
        "mein theek hun shukriya",
    ]
    for s in samples:
        print(f"{s}  ->  {roman_to_urdu(s)}")

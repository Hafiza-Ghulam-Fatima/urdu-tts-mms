"""
Offline Roman Urdu -> Urdu transliteration.
No internet, no heavy ML libraries. Two layers:
1. A dictionary of common Roman Urdu words (most accurate)
2. A rule-based phonetic fallback for words not in the dictionary
"""

COMMON_WORDS = {
    # Pronouns
    "ap": "آپ", "aap": "آپ", "tum": "تم", "tu": "تو", "main": "میں", "mein": "میں",
    "hum": "ہم", "wo": "وہ", "woh": "وہ", "ye": "یہ", "yeh": "یہ",
    "us": "اس", "is": "اس", "unhein": "انہیں", "usay": "اسے", "isay": "اسے",
    "mujhe": "مجھے", "tumhein": "تمہیں", "hamein": "ہمیں", "unko": "ان کو",
    "mera": "میرا", "meri": "میری", "mere": "میرے",
    "tera": "تیرا", "teri": "تیری", "tere": "تیرے",
    "hamara": "ہمارا", "hamari": "ہماری", "hamare": "ہمارے",
    "tumhara": "تمہارا", "tumhari": "تمہاری", "tumhare": "تمہارے",
    "uska": "اس کا", "uski": "اس کی", "unka": "ان کا",
    "khud": "خود", "apna": "اپنا", "apni": "اپنی",

    # To be / helping verbs
    "hun": "ہوں", "hoon": "ہوں", "ho": "ہو", "hai": "ہے", "hain": "ہیں",
    "tha": "تھا", "thi": "تھی", "thay": "تھے",
    "ga": "گا", "gi": "گی", "gay": "گے", "raha": "رہا", "rahi": "رہی", "rahay": "رہے",

    # Common verbs
    "karna": "کرنا", "karo": "کرو", "kiya": "کیا", "kia": "کیا", "karta": "کرتا",
    "karti": "کرتی", "karte": "کرتے", "jana": "جانا", "gaya": "گیا", "gayi": "گئی",
    "aana": "آنا", "aaya": "آیا", "aayi": "آئی", "dena": "دینا", "diya": "دیا",
    "lena": "لینا", "liya": "لیا", "dekhna": "دیکھنا", "dekha": "دیکھا",
    "sunna": "سننا", "suna": "سنا", "kehna": "کہنا", "kaha": "کہا",
    "bolna": "بولنا", "bola": "بولا", "khana": "کھانا", "khaya": "کھایا",
    "peena": "پینا", "piya": "پیا", "sona": "سونا", "soya": "سویا",
    "uthna": "اٹھنا", "uthaya": "اٹھایا", "chalna": "چلنا", "chala": "چلا",
    "baithna": "بیٹھنا", "baitha": "بیٹھا", "milna": "ملنا", "mila": "ملا",
    "samajhna": "سمجھنا", "samjha": "سمجھا", "likhna": "لکھنا", "likha": "لکھا",
    "parhna": "پڑھنا", "parha": "پڑھا", "chahna": "چاہنا", "chahta": "چاہتا",
    "chahiye": "چاہیے", "sakta": "سکتا", "sakti": "سکتی", "sakte": "سکتے",

    # Question words
    "kaisay": "کیسے", "kaise": "کیسے", "kya": "کیا", "kyun": "کیوں",
    "kahan": "کہاں", "kab": "کب", "kaun": "کون", "kitna": "کتنا",
    "kitne": "کتنے", "kitni": "کتنی", "kaunsa": "کونسا",

    # Common adjectives
    "acha": "اچھا", "accha": "اچھا", "achi": "اچھی", "buri": "بری", "bura": "برا",
    "theek": "ٹھیک", "sahi": "صحیح", "ghalat": "غلط", "naya": "نیا", "purana": "پرانا",
    "bara": "بڑا", "bari": "بڑی", "chota": "چھوٹا", "choti": "چھوٹی",
    "lamba": "لمبا", "lambi": "لمبی", "khubsurat": "خوبصورت", "sundar": "سندر",
    "garam": "گرم", "thanda": "ٹھنڈا", "saaf": "صاف", "ganda": "گندا",
    "asaan": "آسان", "mushkil": "مشکل", "tez": "تیز", "dheema": "دھیما",

    # Common adverbs / connectors
    "aur": "اور", "ya": "یا", "lekin": "لیکن", "magar": "مگر", "phir": "پھر",
    "abhi": "ابھی", "ab": "اب", "pehle": "پہلے", "baad": "بعد", "sath": "ساتھ",
    "bhi": "بھی", "sab": "سب", "sirf": "صرف", "bas": "بس", "shayad": "شاید",
    "zaroor": "ضرور", "yaqeenan": "یقیناً", "aksar": "اکثر", "kabhi": "کبھی",
    "hamesha": "ہمیشہ", "jald": "جلد", "der": "دیر", "waqai": "واقعی",

    # Prepositions / particles
    "ka": "کا", "ki": "کی", "ke": "کے", "ko": "کو", "se": "سے",
    "par": "پر", "pe": "پے", "tak": "تک", "liye": "لیے", "waghera": "وغیرہ",

    # Common nouns — people/places
    "log": "لوگ", "aadmi": "آدمی", "aurat": "عورت", "bacha": "بچہ", "bachay": "بچے",
    "dost": "دوست", "ghar": "گھر", "school": "اسکول", "kaam": "کام", "daftar": "دفتر",
    "bazar": "بازار", "shehar": "شہر", "gaon": "گاؤں", "mulk": "ملک", "duniya": "دنیا",
    "sadak": "سڑک", "kamra": "کمرا", "darwaza": "دروازہ", "khidki": "کھڑکی",
    "ammi": "امی", "abbu": "ابو", "bhai": "بھائی", "behn": "بہن", "beta": "بیٹا",
    "beti": "بیٹی", "dada": "دادا", "dadi": "دادی", "nana": "نانا", "nani": "نانی",
    "ustaad": "استاد", "shagird": "شاگرد", "doctor": "ڈاکٹر", "engineer": "انجینئر",

    # Time
    "din": "دن", "raat": "رات", "subah": "صبح", "shaam": "شام", "dopeher": "دوپہر",
    "waqt": "وقت", "ghanta": "گھنٹہ", "minute": "منٹ", "second": "سیکنڈ",
    "aaj": "آج", "kal": "کل", "parso": "پرسوں", "hafta": "ہفتہ", "mahina": "مہینہ",
    "saal": "سال", "mausam": "موسم", "garmi": "گرمی", "sardi": "سردی",
    "khushgawar": "خوشگوار", "barish": "بارش", "dhoop": "دھوپ",

    # Food / daily items
    "pani": "پانی", "chai": "چائے", "roti": "روٹی", "chawal": "چاول",
    "doodh": "دودھ", "phal": "پھل", "sabzi": "سبزی", "gosht": "گوشت",
    "namak": "نمک", "cheeni": "چینی", "mez": "میز", "kursi": "کرسی",
    "kitab": "کتاب", "qalam": "قلم", "mobile": "موبائل", "computer": "کمپیوٹر",
    "gaari": "گاڑی", "paisa": "پیسہ", "paisay": "پیسے",

    # Emotions / states
    "zindagi": "زندگی", "pyar": "پیار", "mohabbat": "محبت", "dil": "دل",
    "khushi": "خوشی", "gham": "غم", "dua": "دعا", "umeed": "امید",
    "khauf": "خوف", "dar": "ڈر", "ghussa": "غصہ", "hairan": "حیران",
    "pareshan": "پریشان", "mutmain": "مطمئن", "thaka": "تھکا",

    # Greetings / responses
    "shukriya": "شکریہ", "nahi": "نہیں", "nahin": "نہیں", "haan": "ہاں", "ji": "جی",
    "salam": "سلام", "khuda": "خدا", "hafiz": "حافظ", "assalam": "السلام",
    "walaikum": "وعلیکم", "mubarak": "مبارک", "maazrat": "معذرت", "maaf": "معاف",

    # Numbers
    "aik": "ایک", "ek": "ایک", "do": "دو", "teen": "تین", "char": "چار",
    "panch": "پانچ", "che": "چھ", "saat": "سات", "aath": "آٹھ",
    "nau": "نو", "das": "دس", "sau": "سو", "hazar": "ہزار",

    # Misc common
    "koi": "کوئی", "kuch": "کچھ", "bahut": "بہت", "bohat": "بہت",
    "zyada": "زیادہ", "kam": "کم",
}

# Phonetic rules, longest patterns first (order matters)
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
            i += 1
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

import re, unicodedata, numpy as np, pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import StandardScaler
from sklearn.metrics.pairwise import cosine_similarity

ARABIC_RANGE = re.compile(r"[\u0600-\u06FF]")
AR_DIAC = re.compile(r"[\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED]")

# Minimal Unicode/whitespace normalization that keeps domain tokens
def basic_clean(s: str) -> str:
    s = unicodedata.normalize("NFC", s or "")
    s = s.replace("\u200b","")                            # zero-width
    s = s.translate(str.maketrans({"–":"-", "—":"-",
                                   "‘":"'", "’":"'", "“":'"', "”":'"'}))
    s = re.sub(r"\s+", " ", s).strip()
    return s

def normalize_ar(s: str) -> str:
    s = basic_clean(s)
    s = s.replace("ـ","")                                 # tatweel
    s = AR_DIAC.sub("", s)  

    # Normalize compatibility glyphs back to base Arabic letters
    s = unicodedata.normalize("NFKC", s)
    # Collapse spaces (these strings often have spaces between every char)

    s = re.sub(r"\s+", " ", s).strip()                              # diacritics
    
    s = (s.replace("أ","ا").replace("إ","ا").replace("آ","ا")
           .replace("ى","ي")#.replace("ة","ه")            # keep or map; be consistent
           .replace("ؤ","و").replace("ئ","ي"))
    s = s.translate(str.maketrans("٠١٢٣٤٥٦٧٨٩","0123456789"))
    return s

def normalize_en(s: str) -> str:
    s = basic_clean(s).lower()
    # keep digits, letters, dash/slash/dot (important for SKUs like M12x1.75, SS-316, 3/4")
    s = re.sub(r"[^\w\s\-/\.]", " ", s)
    s = re.sub(r"\s+"," ", s).strip()
    return s

# Simple language hint: if string contains Arabic letters, treat as Arabic
def is_arabic(s): return bool(ARABIC_RANGE.search(s))


if __name__ == "__main__":
    pass

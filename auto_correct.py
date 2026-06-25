from textblob import TextBlob

def correct_text(text):
    try:
        corrected = str(TextBlob(text.lower()).correct())
        return corrected.upper()
    except:
        return text
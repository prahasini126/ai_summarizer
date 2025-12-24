from transformers import pipeline

# Use lightweight, fast model
summarizer = pipeline("summarization", model="sshleifer/distilbart-cnn-12-6")

def generate_summary(text, length="medium"):
    text = text.strip()
    if not text:
        return "Please enter some text to summarize."

    # Limit input length for performance
    if len(text) > 1024:
        text = text[:1024]

    # Set max_length and min_length based on selected summary detail
    if length == "short":
        max_len, min_len = 60, 20
    elif length == "detailed":
        max_len, min_len = 180, 60
    else:  # default to "medium"
        max_len, min_len = 130, 30

    result = summarizer(text, max_length=max_len, min_length=min_len, do_sample=False)
    return result[0]['summary_text']

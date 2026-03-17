from transformers import MBartForConditionalGeneration, MBart50TokenizerFast
from langdetect import detect

# Load model
MODEL_NAME = "facebook/mbart-large-50-many-to-many-mmt"

tokenizer = MBart50TokenizerFast.from_pretrained(MODEL_NAME)
model = MBartForConditionalGeneration.from_pretrained(MODEL_NAME)


# Detect language
def detect_language(text):
    try:
        return detect(text)
    except:
        return "en"


# Translation function (UPDATED)
def translate_text(text, target_lang):

    text = text.strip()

    # Detect language automatically
    detected_lang = detect_language(text)

    # Language mapping
    lang_map = {
        "en": "en_XX",
        "hi": "hi_IN",
        "te": "te_IN",
        "fr": "fr_XX",
        "es": "es_XX"
    }

    source_lang = lang_map.get(detected_lang, "en_XX")

    tokenizer.src_lang = source_lang

    # Tokenize
    encoded = tokenizer(text, return_tensors="pt", truncation=True)

    # Generate translation
    generated_tokens = model.generate(
        **encoded,
        forced_bos_token_id=tokenizer.lang_code_to_id[target_lang],
        max_length=200,
        num_beams=5,
        early_stopping=True
    )

    # Decode output
    translation = tokenizer.batch_decode(generated_tokens, skip_special_tokens=True)

    return translation[0], source_lang
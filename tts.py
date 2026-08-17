"""
Urdu + Roman Urdu Text-to-Speech (fully offline after first model download).
Model: facebook/mms-tts-urd-script_arabic (Meta MMS-TTS)
"""

from transformers import VitsModel, AutoTokenizer
import torch
import scipy.io.wavfile
from roman_to_urdu import roman_to_urdu

model = VitsModel.from_pretrained("facebook/mms-tts-urd-script_arabic")
tokenizer = AutoTokenizer.from_pretrained("facebook/mms-tts-urd-script_arabic")


def normalize(text):
    """Clean up Urdu script variants (Arabic vs Urdu letter forms)."""
    replacements = {
        'ي': 'ی', 'ك': 'ک', 'ة': 'ہ',
        '‌': '', '‍': '',
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
    return ' '.join(text.split()).strip()


def text_to_speech(text, filename, input_mode="urdu"):
    """
    input_mode: "urdu" for Urdu-script text, "roman" for Roman Urdu text.
    """
    if input_mode == "roman":
        text = roman_to_urdu(text)
        print("Converted to Urdu script:", text)

    text = normalize(text)
    inputs = tokenizer(text, return_tensors="pt")

    with torch.no_grad():
        output = model(**inputs).waveform

    scipy.io.wavfile.write(filename, rate=model.config.sampling_rate, data=output.float().numpy().T)
    print("Saved:", filename)


if __name__ == "__main__":
    text_to_speech("آج موسم بہت خوشگوار ہے", "output_urdu.wav", input_mode="urdu")
    text_to_speech("ap kaisay hain", "output_roman1.wav", input_mode="roman")
    text_to_speech("aaj mausam bohat khushgawar hai", "output_roman2.wav", input_mode="roman")
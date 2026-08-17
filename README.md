# Urdu TTS — MMS

Offline-capable Urdu + Roman Urdu text-to-speech, built on Meta's [MMS-TTS](https://huggingface.co/facebook/mms-tts-urd-script_arabic) model.

- **Urdu script** input → speech directly
- **Roman Urdu** input → converted to Urdu script offline (local dictionary + phonetic fallback, no internet/API needed), then spoken
- Runs on CPU, no GPU required
- Model downloads once (~150–200MB) on first run, then works fully offline

## Project structure

```
urdu-tts-mms/
├── backend/
│   ├── app.py              # FastAPI server — POST /synthesize
│   └── roman_to_urdu.py    # offline Roman Urdu -> Urdu script transliteration
├── frontend/
│   └── app.html            # simple test UI (Urdu script / Roman Urdu toggle)
├── requirements.txt
└── README.md
```

## Setup

**1. Clone the repo**
```powershell
git clone <repo-url>
cd urdu-tts-mms
```

**2. Create a virtual environment**
```powershell
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux
```

**3. Install dependencies**
```powershell
pip install -r requirements.txt
```

## Running it

**1. Start the backend** (from the `backend/` folder):
```powershell
cd backend
uvicorn app:app --reload --port 8000
```
First run will download the model — wait for `Model loaded.` in the terminal before testing.

**2. Open the frontend**

Either open `frontend/app.html` directly by double-clicking it, or serve it:
```powershell
cd frontend
python -m http.server 5500
```
Then visit `http://localhost:5500/app.html`.

**3. Test it**

Pick "Urdu Script" or "Roman Urdu" mode, type a sentence, hit Generate.

- Urdu script example: `آج موسم بہت خوشگوار ہے`
- Roman Urdu example: `aaj mausam bohat khushgawar hai`

## API

```
POST /synthesize
Content-Type: application/json

{
  "text": "aaj mausam bohat khushgawar hai",
  "input_mode": "roman"      // or "urdu"
}
```
Returns: `audio/wav` bytes.

```
GET /health
```
Returns: `{"status": "ok", "model": "facebook/mms-tts-urd-script_arabic"}`

## Notes

- Roman Urdu conversion is dictionary-based and offline — coverage is good for common words/sentences but not exhaustive. Extend `COMMON_WORDS` in `backend/roman_to_urdu.py` as needed.
- Single fixed voice (no voice selection, no cloning) — this is MMS-TTS's baseline/fallback model in this project. Voice cloning is being evaluated separately (XTTS-v2-Urdu-FT / OmniVoice, GPU-dependent).

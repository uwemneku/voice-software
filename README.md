# voice-software

Local MLX scripts for text-to-speech, image generation, and video generation.

## Requirements

- macOS (Apple Silicon recommended for MLX)
- Python 3.11
- Disk space for model caches (can be large)

## Setup

1. Create and activate virtual environment:

```bash
python3.11 -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

3. Configure Hugging Face token:

```bash
cp .env.example .env
# edit .env and set HF_TOKEN
```

Then export before running scripts:

```bash
export HF_TOKEN="your_token"
```

## Run scripts

### Text-to-speech

```bash
python start.py
```

Output: `generated.wav`

### Image generation/editing

```bash
python image.py
```

Output: `generated.png`

### Video generation

```bash
python video.py
```

Output: `generated.mp4`

## Notes

- First run downloads model weights into `~/.cache/huggingface/hub`.
- Download sizes vary by selected model checkpoints.
- Do not commit `.venv`, `.env`, or cache directories.

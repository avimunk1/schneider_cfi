# Image Enhancement Script

This utility script downloads an image from a URL, analyzes it with Gemini's vision model, and generates an enhanced high-quality version using Gemini 2.5 Flash Image.

## Features

- Downloads images from any URL
- Two-step enhancement process:
  1. Analyzes the image with Gemini vision model to create a detailed description
  2. Generates a new enhanced version based on that description
- Automatically saves to `~/Downloads` with `_fix` suffix
- Handles errors gracefully with clear error messages

## Prerequisites

1. Python 3.10+ with dependencies installed:
   ```bash
   cd backend
   uv venv && source .venv/bin/activate
   uv pip install -r requirements.txt
   ```

2. Make sure `GOOGLE_GENAI_API_KEY` is set in `backend/.env` file:
   ```bash
   GOOGLE_GENAI_API_KEY=your-api-key-here
   ```
   
   The script automatically loads environment variables from the `.env` file using `python-dotenv`.

## Usage

### Basic Usage

```bash
cd backend
source .venv/bin/activate
python3 scripts/enhance_image.py <image_url>
```

### Examples

**Enhance a photo:**
```bash
python3 scripts/enhance_image.py "https://example.com/photo.jpg"
```

**Enhance from a CDN:**
```bash
python3 scripts/enhance_image.py "https://picsum.photos/800/600"
```

### Output

The enhanced image will be saved to:
```
/Users/avimunk/Downloads/{original_name}_fix.{extension}
```

If a file with the same name exists, it will append a number (e.g., `photo_fix_1.jpg`).

## How It Works

1. **Download**: Fetches the image from the provided URL
2. **Analysis**: Uses Gemini 2.0 Flash vision model to analyze and describe the image in detail
3. **Enhancement**: Uses Gemini 2.5 Flash Image to generate a new high-quality version based on the description
4. **Save**: Saves the enhanced image to your Downloads folder with `_fix` suffix

## Technical Notes

- The script uses a two-step process because Gemini's image generation model cannot directly enhance existing images (it blocks recitation/copying)
- The vision model creates a detailed description, which is then used to generate a new enhanced version
- This approach produces high-quality results while respecting content policies

## Troubleshooting

**API Key Error:**
```
❌ GOOGLE_GENAI_API_KEY environment variable not set
```
Solution: Make sure the API key is set in `backend/.env` file. The script automatically loads it using `python-dotenv`.

**Download Failed:**
```
❌ Failed to download image
```
Solution: Check that the URL is accessible and points to a valid image.

**Content Blocked:**
```
❌ Content blocked or filtered
```
Solution: The image may contain content that violates Gemini's content policies. Try a different image.

## Integration

This script is standalone but uses the same `google-genai` library and patterns as the main communication board application in [`backend/app/tools/image_gen.py`](/Users/avimunk/Curserprojects/schneider_cfi/backend/app/tools/image_gen.py).


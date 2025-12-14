#!/usr/bin/env python3
"""
Image Quality Enhancement Utility

Downloads an image from a URL, uses Gemini 2.5 Flash Image to enhance its quality,
and saves the improved version to ~/Downloads with a "_fix" suffix.

Usage:
    python enhance_image.py <image_url>
    
Example:
    python enhance_image.py https://example.com/photo.jpg
"""

import os
import sys
import base64
import argparse
import tempfile
from pathlib import Path
from urllib.parse import urlparse
from typing import Optional

import requests
from google import genai
from PIL import Image
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv(Path(__file__).parent.parent / ".env")

# Debug: Print API key info (first/last 4 chars for security)
_api_key_debug = os.getenv("GOOGLE_GENAI_API_KEY", "NOT_SET")
if _api_key_debug != "NOT_SET" and len(_api_key_debug) > 8:
    print(f"🔑 Using API Key: {_api_key_debug[:4]}...{_api_key_debug[-4:]} (length: {len(_api_key_debug)})")
else:
    print(f"⚠️  GOOGLE_GENAI_API_KEY: {_api_key_debug}")


def validate_url(url: str) -> bool:
    """Validate that the URL is properly formatted"""
    try:
        result = urlparse(url)
        return all([result.scheme, result.netloc])
    except Exception:
        return False


def get_filename_from_url(url: str) -> str:
    """Extract filename from URL, with fallback to generic name"""
    parsed = urlparse(url)
    path = parsed.path
    filename = path.split('/')[-1] if '/' in path else 'image.jpg'
    
    # Ensure we have an extension
    if '.' not in filename:
        filename = f"{filename}.jpg"
    
    return filename


def download_image(url: str, temp_dir: Path) -> Optional[Path]:
    """Download image from URL to temporary location"""
    try:
        print(f"📥 Downloading image from {url}...")
        response = requests.get(url, timeout=30, stream=True)
        response.raise_for_status()
        
        # Get filename and save to temp directory
        filename = get_filename_from_url(url)
        temp_path = temp_dir / filename
        
        with open(temp_path, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        
        print(f"✓ Downloaded successfully: {temp_path.name}")
        return temp_path
        
    except requests.RequestException as e:
        print(f"❌ Failed to download image: {e}", file=sys.stderr)
        return None
    except Exception as e:
        print(f"❌ Unexpected error during download: {e}", file=sys.stderr)
        return None


def analyze_image_with_gemini(image_path: Path, api_key: str) -> Optional[str]:
    """Use Gemini vision model to analyze and describe the image in detail"""
    try:
        print("🔍 Analyzing image with Gemini vision model...")
        
        # Read the image file
        with open(image_path, 'rb') as f:
            image_data = f.read()
        
        # Create Gemini client
        client = genai.Client(api_key=api_key)
        
        # Prepare the analysis prompt
        analysis_prompt = (
            "Analyze this image in great detail. Describe:\n"
            "1. The main subject and objects\n"
            "2. Colors, lighting, and atmosphere\n"
            "3. Composition and style\n"
            "4. Any important details or textures\n"
            "Provide a comprehensive description that could be used to recreate a high-quality version of this image."
        )
        
        # Send to vision model
        response = client.models.generate_content(
            model="gemini-2.0-flash-exp",
            contents=[{
                "role": "user",
                "parts": [
                    {"text": analysis_prompt},
                    {
                        "inline_data": {
                            "mime_type": "image/jpeg" if image_path.suffix.lower() in ['.jpg', '.jpeg'] else "image/png",
                            "data": base64.b64encode(image_data).decode('utf-8')
                        }
                    }
                ]
            }],
        )
        
        if response and response.candidates:
            candidate = response.candidates[0]
            if candidate.content and hasattr(candidate.content, 'parts'):
                for part in candidate.content.parts:
                    if hasattr(part, 'text') and part.text:
                        print(f"✓ Image analyzed successfully")
                        return part.text
        
        print("❌ Could not get image description", file=sys.stderr)
        return None
        
    except Exception as e:
        print(f"❌ Image analysis failed: {e}", file=sys.stderr)
        return None


def enhance_image_with_gemini(image_path: Path) -> Optional[bytes]:
    """Use Gemini to enhance the image quality via description -> regeneration"""
    api_key = os.getenv("GOOGLE_GENAI_API_KEY")
    if not api_key:
        print("❌ GOOGLE_GENAI_API_KEY environment variable not set", file=sys.stderr)
        print("   Please set it in your environment or .env file", file=sys.stderr)
        return None
    
    try:
        # Step 1: Analyze the image to get a detailed description
        description = analyze_image_with_gemini(image_path, api_key)
        if not description:
            return None
        
        # Step 2: Generate an enhanced version based on the description
        print("🎨 Generating enhanced version with Gemini 2.5 Flash Image...")
        
        # Create Gemini client
        client = genai.Client(api_key=api_key)
        
        # Prepare the generation prompt
        generation_prompt = (
            f"Create a high-quality, detailed, and visually stunning image based on this description:\n\n"
            f"{description}\n\n"
            f"Make it sharp, vibrant, professionally composed, and visually appealing. "
            f"Use excellent lighting and high resolution."
        )
        
        # Generate new enhanced image
        response = client.models.generate_content(
            model="gemini-2.5-flash-image",
            contents=[{
                "role": "user",
                "parts": [{"text": generation_prompt}]
            }],
        )
        
        # Extract enhanced image from response
        if response and response.candidates:
            candidate = response.candidates[0]
            
            # Check for safety filter blocks
            if hasattr(candidate, 'finish_reason'):
                finish_reason = str(candidate.finish_reason)
                if 'SAFETY' in finish_reason or 'RECITATION' in finish_reason:
                    print(f"❌ Content blocked or filtered: {candidate.finish_reason}", file=sys.stderr)
                    return None
            
            # Check if content exists
            if not candidate.content or not hasattr(candidate.content, 'parts'):
                print(f"❌ No content in response. Finish reason: {getattr(candidate, 'finish_reason', 'unknown')}", file=sys.stderr)
                return None
            
            # Look for image data in response
            for part in candidate.content.parts:
                if hasattr(part, "inline_data") and part.inline_data and part.inline_data.data:
                    raw_data = part.inline_data.data
                    
                    # Handle both bytes and base64 string
                    if isinstance(raw_data, bytes):
                        enhanced_image_data = raw_data
                    else:
                        enhanced_image_data = base64.b64decode(raw_data)
                    
                    print(f"✓ Image enhanced successfully ({len(enhanced_image_data):,} bytes)")
                    return enhanced_image_data
        
        print("❌ No enhanced image data in Gemini response", file=sys.stderr)
        return None
        
    except Exception as e:
        print(f"❌ Gemini enhancement failed: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        return None


def save_enhanced_image(enhanced_data: bytes, original_filename: str) -> Optional[Path]:
    """Save enhanced image to Downloads directory with _fix suffix"""
    try:
        downloads_dir = Path.home() / "Downloads"
        downloads_dir.mkdir(parents=True, exist_ok=True)
        
        # Parse original filename
        name_parts = original_filename.rsplit('.', 1)
        if len(name_parts) == 2:
            base_name, extension = name_parts
        else:
            base_name = original_filename
            extension = 'png'
        
        # Create output filename with _fix suffix
        output_filename = f"{base_name}_fix.{extension}"
        output_path = downloads_dir / output_filename
        
        # Handle filename conflicts
        counter = 1
        while output_path.exists():
            output_filename = f"{base_name}_fix_{counter}.{extension}"
            output_path = downloads_dir / output_filename
            counter += 1
        
        # Save the enhanced image
        with open(output_path, 'wb') as f:
            f.write(enhanced_data)
        
        print(f"💾 Enhanced image saved to: {output_path}")
        return output_path
        
    except Exception as e:
        print(f"❌ Failed to save enhanced image: {e}", file=sys.stderr)
        return None


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description="Enhance image quality using Gemini 2.5 Flash Image",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Example:
  python enhance_image.py https://example.com/photo.jpg
  
Environment:
  GOOGLE_GENAI_API_KEY - Required Google Gemini API key
        """
    )
    parser.add_argument('image_url', help='URL of the image to enhance')
    
    args = parser.parse_args()
    
    # Validate URL
    if not validate_url(args.image_url):
        print(f"❌ Invalid URL: {args.image_url}", file=sys.stderr)
        sys.exit(1)
    
    # Create temporary directory for downloaded image
    with tempfile.TemporaryDirectory() as temp_dir:
        temp_path = Path(temp_dir)
        
        # Step 1: Download image
        downloaded_image = download_image(args.image_url, temp_path)
        if not downloaded_image:
            sys.exit(1)
        
        # Step 2: Enhance with Gemini
        enhanced_data = enhance_image_with_gemini(downloaded_image)
        if not enhanced_data:
            sys.exit(1)
        
        # Step 3: Save to Downloads
        output_path = save_enhanced_image(enhanced_data, downloaded_image.name)
        if not output_path:
            sys.exit(1)
    
    print("\n✅ Success! Image enhancement complete.")
    sys.exit(0)


if __name__ == "__main__":
    main()


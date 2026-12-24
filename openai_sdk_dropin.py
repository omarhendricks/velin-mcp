"""Drop-in OpenAI SDK example for ultra-low-cost batch images ($0.010/img flat 1K–4K = $10 for 1,000 images).

pip install openai
export VELIN_API_KEY="vlk_YOUR_KEY"
python examples/python/openai_sdk_dropin.py
"""
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("VELIN_API_KEY", "vlk_YOUR_KEY"),
    base_url="https://velin.72agi.com/v1",
)

# Use "image2.5-mid" for $0.010 flat (1K/2K/4K) — ~$10 per 1,000 images
# Or "nano-banana-3" ($0.037 flat 1K–8K) / "gpt-image-2.6" ($0.037 flat)
response = client.images.generate(
    model="image2.5-mid",
    prompt="Minimalist matte ceramic pour-over coffee dripper on warm oak table, soft morning studio light",
    size="1024x1024",
)

print("Generated image URL:", response.data[0].url)

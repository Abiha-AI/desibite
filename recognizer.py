"""
recognizer.py - photo -> dish name, using CLIP (zero-shot, no training needed).

CLIP is a model that was already trained on millions of image + text pairs.
We give it the photo and a text prompt for every dish in our CSV, and it tells us
which text matches the photo best. Adding a dish to food.csv automatically
teaches the recognizer that dish.
"""
import io

import streamlit as st
from PIL import Image

MODEL_NAME = "openai/clip-vit-base-patch32"  # the smallest CLIP model


@st.cache_resource(show_spinner="Loading the food recognition model (first time only)...")
def _load_model():
    from transformers import CLIPModel, CLIPProcessor

    model = CLIPModel.from_pretrained(MODEL_NAME)
    processor = CLIPProcessor.from_pretrained(MODEL_NAME)
    model.eval()
    return model, processor


@st.cache_data(show_spinner=False)
def recognize_dish(image_bytes, dish_names, top_k=3):
    """Return the best guesses as a list like [("Chicken Biryani", 0.62), ...]."""
    import torch

    model, processor = _load_model()
    image = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    names = list(dish_names)
    prompts = [f"a photo of {name}, a Pakistani dish" for name in names]

    inputs = processor(text=prompts, images=image, return_tensors="pt", padding=True)
    with torch.no_grad():
        outputs = model(**inputs)

    probs = outputs.logits_per_image.softmax(dim=1)[0]
    best = probs.topk(min(top_k, len(names)))
    return [(names[int(i)], float(p)) for p, i in zip(best.values, best.indices)]

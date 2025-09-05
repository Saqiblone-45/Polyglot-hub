# backend/app/models/hf_client.py
import os
import requests

HF_TOKEN = os.getenv('HF_API_TOKEN')
HF_API = 'https://api-inference.huggingface.co/models'
HEADERS = {'Authorization': f'Bearer {HF_TOKEN}'}


def hf_request(model_id: str, payload: dict, stream=False):
    url = f"{HF_API}/{model_id}"
    resp = requests.post(url, headers=HEADERS, json=payload, stream=stream, timeout=60)
    resp.raise_for_status()
    return resp


# Example thin helpers

def summarize_text(text: str, model_id: str = 'facebook/bart-large-cnn') -> str:
    payload = {"inputs": text}
    resp = hf_request(model_id, payload)
    data = resp.json()
    # inference API returns list/dict depending on model
    if isinstance(data, list):
        return data[0].get('summary_text') or data[0].get('generated_text')
    return data


def image_caption(image_bytes: bytes, model_id: str = 'Salesforce/blip-image-captioning-base') -> str:
    # For image->text we send bytes as files
    url = f"{HF_API}/{model_id}"
    resp = requests.post(url, headers=HEADERS, files={'file': ('image.jpg', image_bytes)})
    resp.raise_for_status()
    data = resp.json()
    if isinstance(data, list):
        return data[0].get('generated_text') or data[0].get('caption')
    return data


def tts_audio(text: str, model_id: str = 'microsoft/speecht5_tts') -> bytes:
    url = f"{HF_API}/{model_id}"
    resp = requests.post(url, headers={**HEADERS, 'Accept': 'audio/wav'}, json={"inputs": text}, stream=True)
    resp.raise_for_status()
    return resp.content  # bytes of audio file
# worker/tasks.py
import os
from pymongo import MongoClient
from backend.app.models.hf_client import summarize_text, image_caption, tts_audio

MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017')
client = MongoClient(MONGO_URI)
db = client['polyglot_hub']


def process_post(post_id: str):
    post = db.posts.find_one({'_id': post_id})
    if not post:
        return
    insights = {}
    if post.get('text'):
        insights['summary'] = summarize_text(post['text'])
    for m in post.get('media', []):
        if m.get('type') == 'image' and m.get('url'):
            # example: download image and caption
            import requests
            r = requests.get(m['url'])
            if r.ok:
                insights.setdefault('images_captions', []).append(image_caption(r.content))
    # store insights
    db.insights.insert_one({'post_id': post_id, 'insights': insights})
    db.posts.update_one({'_id': post_id}, {'$set': {'processed': True}})
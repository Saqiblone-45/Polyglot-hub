# backend/app/api/ingest.py
from fastapi import APIRouter, BackgroundTasks, UploadFile, File
from ..models.db import posts
from ..models.hf_client import image_caption
import aiohttp

router = APIRouter()

@router.post('/ingest/raw')
async def ingest_raw(payload: dict, background_tasks: BackgroundTasks):
    # Called by pollers / webhooks; persist raw post and queue processing
    doc = {**payload, 'processed': False}
    res = await posts.insert_one(doc)
    # In production you'd enqueue a worker job (redis/rq)
    # background_tasks.add_task(process_post, str(res.inserted_id))
    return {"inserted_id": str(res.inserted_id)}

@router.post('/ingest/image')
async def ingest_image(file: UploadFile = File(...)):
    content = await file.read()
    # very small demo: call HF captioning synchronously (better: enqueue)
    caption = image_caption(content)
    doc = {
        'source': 'upload',
        'text': None,
        'media': [{'type': 'image', 'filename': file.filename}],
        'caption': caption,
        'processed': True
    }
    res = await posts.insert_one(doc)
    return {"id": str(res.inserted_id), 'caption': caption}
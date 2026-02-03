import threading
import os
from .downloader import download_video
from .audio import extract_audio
from .transcriber import transcribe
from .aimodel import find_movie
from core.jobs import JOB_STORE

def run_pipeline(job_id, url):
    def task():
        try:
            video = f"tmp/{job_id}.mp4"
            audio = f"tmp/{job_id}.wav"

            download_video(url, video)
            extract_audio(video, audio)
            text = transcribe(audio)
            movie = find_movie(text)

            JOB_STORE[job_id]["status"] = "done"
            JOB_STORE[job_id]["result"] = movie

            os.remove(video)
            os.remove(audio)
        except Exception as e:
            JOB_STORE[job_id]["status"] = "error"
            JOB_STORE[job_id]["result"] = str(e)

    threading.Thread(target=task).start()

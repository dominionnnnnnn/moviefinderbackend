# from yt_dlp import YoutubeDL

# def download_video(url, path):
#     opts = {
#         "format": "mp4/best",
#         "outtmpl": path,
#     }
#     with YoutubeDL(opts) as ydl:
#         ydl.download([url])

import http.client
import json
import requests
from urllib.parse import quote

def download_video(url, path):
    """
    Download TikTok video using RapidAPI TikTok downloader
    """
    # Step 1: Get the download URL from RapidAPI
    conn = http.client.HTTPSConnection("tiktok-video-downloader-api.p.rapidapi.com")
    
    headers = {
        'x-rapidapi-key': "26332a63e8msh4b7b0000f11f6b2p1f9e9bjsnb66a6265a630",
        'x-rapidapi-host': "tiktok-video-downloader-api.p.rapidapi.com"
    }
    
    # URL encode the TikTok URL
    encoded_url = quote(url, safe='')
    
    # Make request to RapidAPI
    conn.request("GET", f"/media?videoUrl={encoded_url}", headers=headers)
    res = conn.getresponse()
    data = res.read()
    conn.close()
    
    # Parse the JSON response
    response_data = json.loads(data.decode("utf-8"))
    
    # Check if downloadUrl exists in response
    if "downloadUrl" not in response_data:
        raise Exception("Download URL not found in API response")
    
    download_url = response_data["downloadUrl"]
    
    # Step 2: Download the video from the download URL
    video_response = requests.get(download_url, stream=True, timeout=60)
    video_response.raise_for_status()
    
    # Step 3: Save the video to the specified path
    with open(path, 'wb') as f:
        for chunk in video_response.iter_content(chunk_size=8192):
            if chunk:
                f.write(chunk)
    
    # Verify the file was created and has content
    import os
    if not os.path.exists(path) or os.path.getsize(path) == 0:
        raise Exception("Failed to download video: file is empty or doesn't exist")
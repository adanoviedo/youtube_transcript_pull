from youtube_transcript_api import YouTubeTranscriptApi
import yt_dlp
import os

def get_channel_video_ids(channel_url, max_videos=20):
    """Extracts video IDs from a YouTube channel."""
    print(f"🔍 Fetching video list from channel...")
    
    ydl_opts = {
        'quiet': True,
        'extract_flat': True,  # Don't download, just get metadata
        'playlistend': max_videos,  # Limit how many videos to grab
    }
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        result = ydl.extract_info(channel_url, download=False)
        
        video_ids = []
        for entry in result['entries']:
            if entry.get('id'):
                video_ids.append(entry['id'])
                print(f"  Found: [{entry['id']}] {entry.get('title', 'Unknown title')}")
        
        return video_ids


def download_transcripts(video_ids):
    """Downloads transcripts for a list of video IDs."""
    os.makedirs("transcripts", exist_ok=True)
    
    ytt = YouTubeTranscriptApi()
    
    for video_id in video_ids:
        try:
            fetched = ytt.fetch(video_id)
            full_text = "\n".join([entry.text for entry in fetched])
            
            filename = f"transcripts/{video_id}.txt"
            with open(filename, "w", encoding="utf-8") as f:
                f.write(full_text)
            
            print(f"✅ Saved: {filename}")
        
        except Exception as e:
            print(f"❌ Failed for {video_id}: {e}")


# --- CONFIGURE THESE ---
CHANNEL_URL = "https://www.youtube.com/@TheLandGeek/videos"
MAX_VIDEOS = 20  # Change this to however many you want

# Run it
video_ids = get_channel_video_ids(CHANNEL_URL, max_videos=MAX_VIDEOS)
print(f"\n📋 Found {len(video_ids)} videos. Downloading transcripts...\n")
download_transcripts(video_ids)
print("\nAll done! Check the 'transcripts' folder.")
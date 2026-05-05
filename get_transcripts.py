from youtube_transcript_api import YouTubeTranscriptApi
import os

# --- PASTE YOUR VIDEO IDs HERE ---
video_ids = [
    "q5TshlP1XJg"  # Replace with real video IDs
    ,"v_EzpF9x2vM"
    ,"9HaHNgBp-80"
    ,"8iGpoVTv0mk"
    ,"Oz3raRTPJn4"
    ,"6PntKfdyZVA"
    ,"jVKhvBptcKY"
]

# Create an output folder for your transcripts
os.makedirs("transcripts", exist_ok=True)

for video_id in video_ids:
    try:
        ytt = YouTubeTranscriptApi()
        fetched = ytt.fetch(video_id)
        
        # Join all the text together
        full_text = "\n".join([entry.text for entry in fetched])
        
        # Save to a .txt file named after the video ID
        filename = f"transcripts/{video_id}.txt"
        with open(filename, "w", encoding="utf-8") as f:
            f.write(full_text)
        
        print(f"✅ Saved: {filename}")
    
    except Exception as e:
        print(f"❌ Failed for {video_id}: {e}")

print("\nAll done! Check the 'transcripts' folder.")
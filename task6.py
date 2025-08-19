from pytube import YouTube
import os

def download_video():
    try:
        # Ask user for video URL
        url = input("Enter YouTube video URL: ")
        yt = YouTube(url)

        # Ask user for download folder
        folder = input("Enter destination folder path: ")

        if not os.path.exists(folder):
            os.makedirs(folder)

        print(f"Downloading: {yt.title}...")
        stream = yt.streams.get_highest_resolution()
        stream.download(output_path=folder)

        print("Download completed successfully!")

    except Exception as e:
        print(f"Error: {e}")

# Run program
download_video()

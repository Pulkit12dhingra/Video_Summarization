# this code is contributed by Pulkit Dhingra
from pytubefix import YouTube
from pytubefix.cli import on_progress

# get audio from video
import moviepy.editor as mp
import os

# speech recognition
import speech_recognition as sr

from utils.transcription import transcribe_audio

# download the video
def download(url,filename,directory = "video" ,save_format = "mp4"):

    youtube_url = url
    yt = YouTube(youtube_url, on_progress_callback = on_progress)
    print(yt.title)
    ys = yt.streams.get_highest_resolution()
    save_path = directory + "/" +filename + "." + save_format
    if os.path.exists(directory):
        ys.download(filename = save_path,max_retries = 3)
    else:
        os.mkdir(directory)
        ys.download(filename =save_path,max_retries = 3)


# get audio file from the video
## this will be used for speech to text transfer
def audio_from_video(video_file,audio_filename,directory = 'audio',save_format = "wav"):

    save_path = directory + '/' + audio_filename + '.' + save_format
    clip = mp.VideoFileClip(video_file)
    if os.path.exists(directory):
        clip.audio.write_audiofile(save_path)
    else:
        os.mkdir(directory)
        clip.audio.write_audiofile(save_path)

# speech to text
def get_text_from_audio(target_file,save_filename,directory = 'text_output'):

    transcript = transcribe_audio(target_file, sr)
    os.makedirs(directory, exist_ok=True)
    filename = os.path.join(directory, save_filename + '.txt')

    with open(filename, "w", encoding="utf-8") as text_file:
        text_file.write(transcript)

    return transcript

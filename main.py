import yt_dlp
import os
import shutil

def check_ffmpeg():
    #Sistemde FFmpeg yüklü mü kontrol eder.
    return shutil.which("ffmpeg") is not None

def progress_hook(d):
    #indirme durumunu takip eder.
    if d["status"] == "downloading":
        print(f"İndiriliyor: {d['_percent_str']} - Hız: {d['_speed_str']} - Kalan: {d['_eta_str']}", end='\r')
    if d["status"] == "finished":
        print("\nDosya indirildi, birleştiriliyor...")

def download_video():
    if not check_ffmpeg():
        print("Hata: Sistemde FFMPEG bulunamadı! Yüksek kalite için lütfen FFmpeg kurun.")
        return

    url = input("Url: ")

    ydl_opts = {
    'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best',
    'merge_output_format': 'mp4',
    'noplaylist': True,
    'progress_hooks': [progress_hook],
    'outtmpl': 'downloads/%(title)s.%(ext)s',
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        print("İndirme başarıyla tamamlandı! Videonuz 'downloads' klasöründe.")
    except Exception as e:
        print(f"Bir hata oluştu: {e}")

if __name__ == "__main__":
    download_video()
import yt_dlp
import os
import shutil
import threading
import platform
import sys
from tkinter import *
from tkinter import filedialog

if platform.system() == "Windows":
    try:
        from ctypes import windll
        windll.shcore.SetProcessDpiAwareness(1)
    except:
        pass

DEFAULT_DOWNLOAD_DIR = os.path.join(os.path.expanduser("~"), "Downloads")
selected_dir = DEFAULT_DOWNLOAD_DIR

cancel_download = False
ydl_instance = None

def get_ffmpeg_path():
    if hasattr(sys, "_MEIPASS"):
        exe_dir = sys._MEIPASS
    else:
        exe_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(exe_dir, "ffmpeg.exe")

def check_ffmpeg():
    local_ffmpeg = get_ffmpeg_path()
    if os.path.exists(local_ffmpeg):
        return True
    return shutil.which("ffmpeg") is not None

def progress_hook(d):
    global cancel_download

    if cancel_download:
        raise Exception("Kullanıcı indirmeyi iptal etti.")
    
    if d["status"] == "downloading":
        percent = d.get('_percent_str', '%0')
        speed = d.get('_speed_str', 'Bilinmiyor')
        eta = d.get('_eta_str', 'Bilinmiyor')
        status_label.config(text=f"İndiriliyor: {percent} | Hız: {speed} | Kalan: {eta}", fg="#0056b3")
        
    if d["status"] == "finished":
        status_label.config(text="Dosya indirildi, işleniyor/dönüştürülüyor...", fg="#28a745")

def select_folder():
    global selected_dir
    folder = filedialog.askdirectory(parent=window, initialdir=selected_dir, title="İndirilecek Klasörü Seçin")
    if folder:
        selected_dir = folder
        folder_label.config(text=f"Kaydedilecek Yer: {selected_dir}")

def open_folder():
    global selected_dir
    if os.path.exists(selected_dir):
        if platform.system() == "Windows":
            os.startfile(selected_dir)
        elif platform.system() == "Darwin":
            os.system(f'open "{selected_dir}"')
        else:
            os.system(f'xdg-open "{selected_dir}"')

def stop_download():
    global cancel_download
    cancel_download = True
    status_label.config(text="İndirme iptal ediliyor...", fg="orange")

def download_video_thread():
    global cancel_download, ydl_instance
    url = entry1.get().strip()
    
    open_folder_button.pack_forget()
    
    if not url:
        status_label.config(text="Hata: Lütfen geçerli bir URL girin!", fg="red")
        return

    if not check_ffmpeg():
        status_label.config(text="Hata: Sistemde FFmpeg bulunamadı! Lütfen kurun.", fg="red")
        return
    
    download_button.pack_forget()
    cancel_button.pack(pady=10, before=status_label)

    cancel_download = False
    status_label.config(text="Video bilgileri alınıyor...", fg="black")
    
    download_type = format_selection.get()
    download_playlist = playlist_var.get()

    ydl_opts = {
        'noplaylist': not download_playlist,
        'progress_hooks': [progress_hook],
        'outtmpl': os.path.join(selected_dir, '%(title)s.%(ext)s'),
        'no_color': True,
        'ffmpeg_location': get_ffmpeg_path(),
    }

    if download_type == "mp3":
        ydl_opts.update({
            'format': 'bestaudio/best',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
        })
    else:
        ydl_opts.update({
            'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
            'merge_output_format': 'mp4',
        })

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl_instance = ydl
            info_dict = ydl.extract_info(url, download=False)
            video_title = info_dict.get('title', 'Bilinmeyen Video')
            
            if 'entries' in info_dict:
                status_label.config(text=f"Oynatma Listesi İndiriliyor: {video_title}", fg="black")
            else:
                status_label.config(text=f"Başlatılıyor: {video_title}", fg="black")
            
            ydl.download([url])
            
        status_label.config(text="İndirme başarıyla tamamlandı!", fg="green")
        open_folder_button.pack(pady=5, before=status_label)
        
    except Exception as e:
        if "Kullanıcı indirmeyi iptal etti" in str(e):
            status_label.config(text="İndirme kullanıcı tarafından iptal edildi.", fg="red")
        else:
            status_label.config(text="Bir hata oluştu. Linki kontrol edin.", fg="red")
    finally:
        cancel_button.pack_forget()
        download_button.pack(pady=10, before=status_label)

def start_download():
    downloader_thread = threading.Thread(target=download_video_thread)
    downloader_thread.start()

window = Tk()
window.title("YouTube Video İndirici")
window.geometry("620x420")
window.config(padx=20, pady=20)

row1 = Frame(window)
row1.pack(fill="x", pady=5)
Label(row1, text="URL Girin:", font=("Arial", 10, "bold"), width=12, anchor="w").pack(side=LEFT)
entry1 = Entry(row1, font=("Arial", 10))
entry1.pack(side=LEFT, fill="x", expand=True, padx=5)
entry1.focus()

row2 = Frame(window)
row2.pack(fill="x", pady=5)
Label(row2, text="Format Seçin:", font=("Arial", 10, "bold"), width=12, anchor="w").pack(side=LEFT)
format_selection = StringVar(value="video")
Radiobutton(row2, text="Video (MP4)", variable=format_selection, value="video").pack(side=LEFT, padx=5)
Radiobutton(row2, text="Sadece Ses (MP3)", variable=format_selection, value="mp3").pack(side=LEFT, padx=5)

row3 = Frame(window)
row3.pack(fill="x", pady=5)
Label(row3, text="Oynatma Listesi:", font=("Arial", 10, "bold"), width=12, anchor="w").pack(side=LEFT)
playlist_var = BooleanVar(value=False)
Checkbutton(row3, text="Eğer link playlist ise tüm listeyi indir", variable=playlist_var).pack(side=LEFT, padx=5)

row4 = Frame(window)
row4.pack(fill="x", pady=5)
Label(row4, text="Konum:", font=("Arial", 10, "bold"), width=12, anchor="w").pack(side=LEFT)
Button(row4, text="Klasör Seç", command=select_folder, font=("Arial", 9)).pack(side=LEFT, padx=5)

folder_label = Label(window, text=f"Kaydedilecek Yer: {selected_dir}", font=("Arial", 9, "italic"), fg="gray", wraplength=550, justify="left")
folder_label.pack(fill="x", pady=5, anchor="w")

Frame(window, height=1, bg="lightgray").pack(fill="x", pady=10)

download_button = Button(window, text="İndirmeyi Başlat", font=("Arial", 11, "bold"), command=start_download, bg="#28a745", fg="white", padx=20, pady=5)
download_button.pack(pady=10)

cancel_button = Button(window, text="🛑 İndirmeyi İptal Et", font=("Arial", 11, "bold"), command=stop_download, bg="#dc3545", fg="white", padx=20, pady=5)

open_folder_button = Button(window, text="📁 İndirilen Klasörü Aç", font=("Arial", 10, "bold"), command=open_folder, bg="#007bff", fg="white", padx=15, pady=3)

status_label = Label(window, text="Hazır. Link girip indirmeyi başlatabilirsiniz.", font=("Arial", 10, "italic"), wraplength=550, justify="center")
status_label.pack(pady=10)

window.mainloop()
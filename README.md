# YouTube Video & Audio Downloader (HD)

Bu araç, YouTube videolarını mevcut olan en yüksek kalitede (1080p, 4K vb.) veya sadece ses (MP3) formatında indirmenizi sağlayan modern bir masaüstü uygulamasıdır.

## 🚀 Özellikler
- **Yüksek Çözünürlük Desteği:** Windows ekran ölçeklendirmesinden etkilenmeyen, net ve canlı (HD) kullanıcı arayüzü.
- **Akıllı FFmpeg Entegrasyonu:** Taşınabilir (Portable) yapısı sayesinde harici bir kuruluma gerek kalmadan video ve sesleri otomatik olarak birleştirir.
- **Gelişmiş İndirme Kontrolü:** İndirme esnasında beliren dinamik **"İptal Et"** butonu ile işlemi güvenli bir şekilde yarıda kesebilme.
- **Anlık İlerleme Takibi:** Temizlenmiş arayüz çıktısı ile indirme yüzdesi, hız ve kalan süre takibi.
- **Oynatma Listesi (Playlist) Desteği:** Tekil videoların yanı sıra tüm oynatma listelerini tek tıkla indirebilme.

## 🛠️ Kurulum ve Çalıştırma

### Geliştiriciler İçin (Python):
1. Gerekli kütüphaneyi yükleyin:
    ```bash
    pip install yt-dlp
   
2. Proje ana dizinine işletim sisteminize uygun ffmpeg yürütülebilir dosyasını ekleyin.

3. Uygulamayı başlatın:
    python main.py

### Taşınabilir Sürüm Oluşturma (Bağımsız .exe):
Uygulamayı başka bilgisayarlarda hiçbir kurulum gerekmeden (FFmpeg dahil gömülü olarak) çalıştırmak üzere paketlemek için terminalde şu komutu çalıştırabilirsiniz:

pyinstaller --noconsole --onefile --add-binary "ffmpeg.exe;." main.py
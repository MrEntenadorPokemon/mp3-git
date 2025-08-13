import os
import yt_dlp
import ffmpeg
import shutil

def descargar_audio(url):
        opciones = {
        'format': 'bestaudio/best',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '320',
        }],
        'outtmpl': '%(title)s.%(ext)s'
    }
        
        with yt_dlp.YoutubeDL(opciones) as ydl:
                info = ydl.extract_info(url, download=True)
                archivo_descargado = f"{info['title']}.mp3"
                print(f"Descargando {info['title']}...")

        destino = os.path.join("Music", archivo_descargado)
        if os.path.exists(archivo_descargado):
                shutil.move(archivo_descargado, destino)
                print(f"Archivo movido a {destino}")
        else:
                print("No se encontro el archivo para moverlo")

if __name__ == "__main__":
        link = input("Ingresa el link de Youtube que deseas descargar: ")
        if not os.path.exists("Music"):
                os.mkdir("Music")
        descargar_audio(link)
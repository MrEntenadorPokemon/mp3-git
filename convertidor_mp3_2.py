import os
import yt_dlp
import ffmpeg
import shutil
import tkinter as tk
from tkinter import messagebox, filedialog
from tkinter.ttk import Progressbar

if not shutil.which("ffmpeg"):
    messagebox.showerror("Error", "FFmpeg no está instalado. Por favor, instala FFmpeg y asegúrate de que esté en tu PATH.")
    exit()



def descargar_audio():
    url = entry_url.get()
    if not url:
        messagebox.showerror("Error", "Por favor, ingresa una URL válida.")
        return
    
    from pathlib import Path
    destino_carpeta = Path.home() / "Music"
    destino_carpeta.mkdir(exist_ok=True)

    opciones = {
        'format': 'bestaudio/best',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '320',
        }],
        'outtmpl': '%(title)s.%(ext)s'
    }

    try:
        with yt_dlp.YoutubeDL(opciones) as ydl:
            label_status.config(text="Descargando...", fg="blue")
            root.update_idletasks()
            info = ydl.extract_info(url, download=True)

            import re
            nombre_limpio = re.sub(r'[\\/*?:"<>|]', '', info['title'])
            archivo_descargado = f"{nombre_limpio}.mp3"
            destino = destino_carpeta / archivo_descargado

            # Verificar si el archivo ya existe
            contador = 1
            destino_final = destino
            while destino_final.exists():
                destino_final = destino_carpeta / f"{nombre_limpio} ({contador}).mp3"
                contador += 1

            if os.path.exists(archivo_descargado):
                shutil.move(archivo_descargado, destino_final)
                label_status.config(text=f"Descarga completa: {destino}", fg="green")
            else:
                label_status.config(text="Error: No se encontró el archivo", fg="red")
    except Exception as e:
        messagebox.showerror("Error", str(e))

#Tamaño de la interfaz
root = tk.Tk()
root.title("Convertidor MP3")
root.geometry("500x250")
root.resizable(False, False)

#Label para la entrada del URL
label_url = tk.Label(root, text = "Ingresa el link de Youtube:")
label_url.pack(pady=10)
entry_url = tk.Entry(root, width=50)
entry_url.pack(pady=5)

#Boton para descargar
btn_descargar = tk.Button(root, text = "Descargar Cancion", command = descargar_audio)
btn_descargar.pack(pady=10)

#Boton para salir
btn_descargar = tk.Button(root, text = "Salir", command = root.quit)
btn_descargar.pack(pady=10)

#Descarga como tal xd
label_status = tk.Label(root, text="", font=("Arial", 10))
label_status.pack(pady=10)

#Que ahora si jale
root.mainloop()

#Y esta madre ya jalo en teoria
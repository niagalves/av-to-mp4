import cv2
import sounddevice as sd
from scipy.io import wavfile
import numpy as np
import os
import imageio
from moviepy import VideoFileClip, AudioFileClip

# ==================== CONFIGURAÇÕES ====================
ID_PLACA_VIDEO = 0 # Mude para 1 ou 2 se a tela ficar preta
FPS = 30
LARGURA = 720
ALTURA = 480
SAMPLE_RATE = 44100  

# Todos os arquivos salvos direto na pasta do script
video_final_mp4 = "fita_cassete_completa.mp4"
temp_video_mp4 = "temp_video_puro.mp4"
temp_audio_wav = "temp_audio_puro.wav"
# =======================================================

cap = cv2.VideoCapture(ID_PLACA_VIDEO + cv2.CAP_DSHOW)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, LARGURA)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, ALTURA)


if not cap.isOpened():
    print("Erro ao acessar a placa de vídeo.")
    exit()

# Gravador estável do ImageIO (Evita o erro de frame do OpenCV)
writer = imageio.get_writer(temp_video_mp4, fps=FPS, codec='libx264', quality=8)

audio_data = []
def audio_callback(indata, frames, time, status):
    audio_data.append(indata.copy())

print("="*60)
print("GRAVAÇÃO INICIADA!")
print("Pressione [Q] na janela do vídeo para PARAR e GERAR O MP4 FINAL.")
print("="*60)

try:
    # Abre o áudio em modo Mono
    stream = sd.InputStream(samplerate=SAMPLE_RATE, channels=1, callback=audio_callback)
    with stream:
        while True:
            ret, frame = cap.read()
            if not ret:
                continue

            # Converte BGR para RGB para salvar sem corromper
            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            writer.append_data(frame_rgb)
            
            # Mostra na tela para você acompanhar
            cv2.imshow('Gravando VHS - Pressione Q para finalizar', frame)

            if cv2.waitKey(1) & 0xFF == ord('q'):
                print("\n[1/3] Captura interrompida. Salvando arquivos brutos...")
                break
except Exception as e:
    print(f"\nErro no áudio: {e}")

# Fecha os dispositivos de captura imediatamente para liberar a fita
cap.release()
writer.close()
cv2.destroyAllWindows()

# Processamento automático e junção no mesmo arquivo
if audio_data:
    # 1. Salva o áudio temporário
    audio_recording = np.concatenate(audio_data, axis=0)
    wavfile.write(temp_audio_wav, SAMPLE_RATE, audio_recording)
    
    print("[2/3] Mesclando áudio e vídeo (Aguarde)...")
    try:
        # Abre os temporários usando os comandos da versão nova do MoviePy
        video_clip = VideoFileClip(temp_video_mp4)
        audio_clip = AudioFileClip(temp_audio_wav)
        
        # Junta o áudio usando o comando correto da sua versão
        video_com_audio = video_clip.with_audio(audio_clip)
        
        # Converte e salva direto no MP4 final de alta qualidade
        video_com_audio.write_videofile(video_final_mp4, codec='libx264', audio_codec='aac', logger=None)
        
        # Fecha os clipes da memória
        video_clip.close()
        audio_clip.close()
        
        print("[3/3] Limpando arquivos temporários...")
        # Apaga a sujeira automaticamente, deixando só o arquivo final perfeito
        if os.path.exists(temp_video_mp4): os.remove(temp_video_mp4)
        if os.path.exists(temp_audio_wav): os.remove(temp_audio_wav)
        
        print("\n" + "="*50)
        print("SUCESSO!")
        print(f"O seu arquivo final com som e imagem está pronto na pasta:")
        print(f"{video_final_mp4}")
        print("="*50)
        
    except Exception as e:
        print(f"\nErro na mesclagem automática: {e}")
        print("Os arquivos brutos foram mantidos na pasta para segurança.")
else:
    print("\nNenhum dado de áudio capturado.")

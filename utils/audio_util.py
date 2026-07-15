"""
🎵 Audio Utility
Funciones para conversión de formatos de audio (MP3 -> OGG/Opus).
Requerido para compatibilidad con Notas de Voz de WhatsApp Cloud API.
"""
import os
import subprocess
from pathlib import Path
from utils.logger import get_logger

logger = get_logger("AudioUtil")

def convert_mp3_to_ogg(mp3_path: str, ogg_path: str) -> bool:
    """
    Convierte un archivo MP3 a OGG/Opus usando ffmpeg.
    
    WhatsApp Cloud API requiere:
    - Container: OGG
    - Codec: Opus
    """
    if not os.path.exists(mp3_path):
        logger.error(f"❌ Archivo origen no encontrado: {mp3_path}")
        return False
        
    try:
        # Comando ffmpeg para conversión a OGG Opus optimizado para WhatsApp
        # -y: sobreescribir si existe
        # -i: input
        # -ac 1: mono (requerido para notas de voz)
        # -ar 16000: frecuencia de muestreo 16kHz (estándar de voz)
        # -c:a libopus: codec opus
        # -b:a 32k: bitrate suficiente para voz clara
        command = [
            'ffmpeg', '-y', 
            '-i', mp3_path, 
            '-ac', '1',
            '-ar', '16000',
            '-c:a', 'libopus', 
            '-b:a', '32k', 
            ogg_path
        ]
        
        logger.info(f"🎵 Convirtiendo {mp3_path} -> {ogg_path}...")
        result = subprocess.run(command, capture_output=True, text=True)
        
        if result.returncode == 0:
            logger.info(f"✅ Conversión exitosa: {ogg_path}")
            return True
        else:
            logger.error(f"❌ Error en ffmpeg: {result.stderr}")
            return False
            
    except Exception as e:
        logger.error(f"❌ Error inesperado en conversión de audio: {e}")
        return False

def ensure_whatsapp_voice_format(audio_path: str) -> str:
    """
    Asegura que el audio esté en formato OGG/Opus para WhatsApp.
    Si es MP3, lo convierte y devuelve la nueva ruta.
    """
    path = Path(audio_path)
    if path.suffix.lower() == '.mp3':
        ogg_path = path.with_suffix('.ogg')
        if convert_mp3_to_ogg(str(path), str(ogg_path)):
            # Opcional: eliminar el MP3 original para ahorrar espacio
            path.unlink(missing_ok=True)
            return str(ogg_path)
    
    return str(path)

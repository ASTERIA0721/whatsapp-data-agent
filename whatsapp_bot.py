"""
📱 EvoDataAgent — WhatsApp Cloud API Bot
Integración directa con la API oficial de Meta via pywa_async + FastAPI.

Reemplaza:
  - webhook_server.py (webhook manual para EvolutionAPI)
  - services/whatsapp_service.py (cliente httpx a EvolutionAPI)
"""
import os
import uuid
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from pywa_async import WhatsApp, types, filters

import config
from evodata_agent import EvoDataAgent
from utils.logger import get_logger

logger = get_logger("WhatsAppBot")


# ══════════════════════════════════════════════════════════════
# 🚀 CICLO DE VIDA DE LA APLICACIÓN (lifespan)
# Reemplaza los @app.on_event deprecated de FastAPI < 0.93
# ══════════════════════════════════════════════════════════════

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Inicializa recursos al arrancar y los limpia al apagar."""
    # --- STARTUP ---
    for directory in [config.TEMP_DIR, config.EXPORTS_DIR, config.LOGS_DIR]:
        os.makedirs(directory, exist_ok=True)
    logger.info("📁 Directorios de sistema inicializados")

    if config.STORAGE_SAVE_FILES:
        from services.storage_provider import get_storage_provider
        storage = get_storage_provider()
        n = storage.cleanup_old_files(config.STORAGE_CLEANUP_DAYS)
        if n > 0:
            logger.info(f"🧹 {n} archivo(s) antiguo(s) eliminados")

    logger.info(f"🚀 {config.AGENT_NAME} v{config.AGENT_VERSION} iniciado — WhatsApp Cloud API (Meta)")

    yield  # La aplicación está corriendo

    # --- SHUTDOWN ---
    logger.info("🔌 Servidor detenido")


# ══════════════════════════════════════════════════════════════
# 🌐 FASTAPI + WHATSAPP CLOUD API CLIENT
# pywa_async se registra automáticamente como middleware en FastAPI
# ══════════════════════════════════════════════════════════════

fastapi_app = FastAPI(
    title=f"{config.AGENT_NAME} API",
    version=config.AGENT_VERSION,
    description="EvoDataAgent — Análisis de datos inteligente via WhatsApp",
    lifespan=lifespan,
)

wa = WhatsApp(
    phone_id=config.WA_PHONE_NUMBER_ID,
    token=config.WA_ACCESS_TOKEN,
    server=fastapi_app,
    verify_token=config.WA_VERIFY_TOKEN,
    app_secret=config.WA_APP_SECRET,
    webhook_endpoint="/webhook",
)

# Singleton del agente (inicializado una vez al arrancar)
agent = EvoDataAgent()


# ══════════════════════════════════════════════════════════════
# 📩 HANDLERS DE MENSAJES ENTRANTES
# ══════════════════════════════════════════════════════════════

@wa.on_raw_update()
async def handle_raw_update(_: WhatsApp, update: dict) -> None:
    """Loguea eventos crudos para diagnóstico (sent, delivered, failed)."""
    logger.info(f"🔍 RAW UPDATE: {update}")


@wa.on_message(filters.text)
async def handle_text(client: WhatsApp, msg: types.Message) -> None:
    """Procesa mensajes de texto y devuelve la respuesta del agente."""
    phone = msg.from_user.wa_id
    logger.info(f"📩 Texto de {phone}: {msg.text[:60]}...")
    await _process_and_reply(client, phone, text=msg.text, is_voice=False)


@wa.on_message(filters.voice)
async def handle_voice(client: WhatsApp, msg: types.Message) -> None:
    """Descarga la nota de voz, la transcribe con Whisper y responde."""
    phone = msg.from_user.wa_id
    logger.info(f"🎤 Nota de voz de {phone}")

    os.makedirs(config.TEMP_DIR, exist_ok=True)
    audio_filename = f"voice_{uuid.uuid4().hex}.ogg"
    audio_path = Path(config.TEMP_DIR) / audio_filename

    try:
        # En pywa_async, si pasamos path y filename, el método descarga y guarda el archivo.
        # Retorna la ruta absoluta del archivo guardado.
        await client.download_media(
            url=msg.audio.url,
            path=config.TEMP_DIR,
            filename=audio_filename
        )
        logger.info(f"✅ Audio guardado: {audio_path}")
        await _process_and_reply(client, phone, text="", is_voice=True, audio_path=str(audio_path))
    except Exception as e:
        logger.error(f"❌ Error procesando voz de {phone}: {e}")
        await client.send_message(
            to=phone,
            text="No pude procesar tu audio. ¿Puedes intentarlo de nuevo o escribir tu mensaje?"
        )
    finally:
        audio_path.unlink(missing_ok=True)


@wa.on_message(~filters.text & ~filters.voice)
async def handle_unsupported(client: WhatsApp, msg: types.Message) -> None:
    """Informa al usuario si envía un tipo de mensaje no soportado."""
    await msg.reply(
        "📎 Solo proceso mensajes de texto y notas de voz por ahora. ¿En qué puedo ayudarte?"
    )


# ══════════════════════════════════════════════════════════════
# 🔄 FLUJO CENTRAL: AGENTE → RESPUESTA
# ══════════════════════════════════════════════════════════════

async def _process_and_reply(
    client: WhatsApp,
    phone: str,
    text: str,
    is_voice: bool,
    audio_path: str | None = None,
) -> None:
    """
    Orquesta el agente y envía la respuesta completa al usuario:
      1. Nota de voz TTS (si habilitado y usuario envió voz)
      2. Texto de respuesta
      3. Archivos adjuntos (PNG, XLSX)
    """
    try:
        result = await agent.process_message(
            message=text,
            phone_number=phone,
            is_voice=is_voice,
            audio_path=audio_path,
        )

        if not result.get("success"):
            error = result.get("error", "Error desconocido")
            logger.error(f"❌ Error del agente para {phone}: {error}")
            await client.send_message(
                to=phone,
                text="Tuve un problema procesando tu solicitud. Por favor intenta de nuevo."
            )
            return

        # 1. Nota de voz TTS (solo si el usuario envió voz y TTS está habilitado)
        voice_note = result.get("voice_note")
        if voice_note:
            voice_path = Path(voice_note)
            if voice_path.exists():
                logger.info(f"📤 Enviando nota de voz: {voice_path}...")
                # Forzamos el mime_type para evitar error 131053 (Media upload error)
                await client.send_voice(
                    to=phone, 
                    voice=str(voice_path),
                    mime_type="audio/ogg; codecs=opus"
                )
                logger.debug(f"✅ Nota de voz despachada a Meta")
                voice_path.unlink(missing_ok=True)
                logger.debug(f"🗑️ Archivo TTS temporal eliminado: {voice_path}")
            else:
                logger.error(f"❌ El archivo de voz no existe: {voice_path}")

        # 2. Texto de respuesta
        response_text = result.get("response", "")
        if response_text:
            await client.send_message(to=phone, text=response_text)

        # 3. Archivos adjuntos generados (PNG → imagen, resto → documento)
        for file_path in result.get("files", []):
            path = Path(file_path)
            if not path.exists():
                logger.warning(f"⚠️ Archivo no encontrado: {file_path}")
                continue

            if path.suffix.lower() in (".png", ".jpg", ".jpeg"):
                await client.send_image(to=phone, image=str(path))
            elif path.suffix.lower() == ".xlsx":
                # WhatsApp requiere MIME type exacto para que el móvil reconozca Excel
                await client.send_document(
                    to=phone, 
                    document=str(path), 
                    filename=path.name,
                    mime_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )
            else:
                # Otros documentos (PDF, etc.)
                await client.send_document(to=phone, document=str(path), filename=path.name)

            # Limpiar si no se quieren conservar
            if not config.STORAGE_SAVE_FILES:
                path.unlink(missing_ok=True)
                logger.debug(f"🗑️ Archivo temporal eliminado: {path}")

        logger.info(f"📤 Respuesta enviada a {phone}")

    except Exception as e:
        from utils.logger import log_error_with_context
        log_error_with_context(logger, e, {"phone": phone, "is_voice": is_voice})
        try:
            await client.send_message(
                to=phone,
                text="Ocurrió un error inesperado. Por favor intenta de nuevo."
            )
        except Exception:
            pass



@fastapi_app.get("/health", tags=["Monitoring"])
def health():
    """Health check endpoint."""
    return {
        "status": "ok",
        "agent": config.AGENT_NAME,
        "version": config.AGENT_VERSION,
        "transport": "WhatsApp Cloud API (pywa_async)",
    }


# ══════════════════════════════════════════════════════════════
# ▶ ENTRYPOINT LOCAL
# ══════════════════════════════════════════════════════════════

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "whatsapp_bot:fastapi_app",
        host="0.0.0.0",
        port=config.WEBHOOK_SERVER_PORT,
        reload=config.DEBUG_MODE,
        log_level="info",
    )

# 🤖 EvoDataAgent

**Agente inteligente de análisis de datos** integrado con WhatsApp Cloud API (Meta) y PostgreSQL. Procesa mensajes de texto y voz, ejecuta consultas SQL, genera visualizaciones y exporta datos a Excel.

![Python](https://img.shields.io/badge/Python-3.12+-blue.svg)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Ready-green.svg)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o-orange.svg)
![WhatsApp](https://img.shields.io/badge/WhatsApp-Cloud%20API-brightgreen.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109+-teal.svg)

---

## 🎯 Características

- 🎤 **Voz → Texto**: Transcripción automática con OpenAI Whisper
- 🗣️ **Texto → Voz**: Respuestas por audio con ElevenLabs TTS (opcional)
- 🗄️ **PostgreSQL via MCP**: Consultas SQL con contexto conversacional
- 📊 **Visualizaciones**: Gráficos PNG con matplotlib/seaborn
- 🧮 **Cálculos estadísticos**: Métricas, correlaciones, outliers
- 📁 **Exportación Excel**: Archivos formateados con estilo corporativo
- 💬 **WhatsApp Cloud API**: Integración oficial de Meta (sin intermediarios)
- 🧠 **Memoria conversacional**: Contexto persistente por usuario (SQLite)
- ⚡ **FastAPI Async**: Procesamiento asíncrono

---

## 📋 Requisitos Previos

- Python 3.12+
- Docker + Docker Compose
- Cuenta de OpenAI con API key
- **Meta Developer App** con WhatsApp Cloud API configurada
  - `WA_PHONE_NUMBER_ID`
  - `WA_ACCESS_TOKEN` (permanente o temporal)
  - `WA_APP_SECRET`
- URL pública HTTPS para webhook (ngrok en desarrollo)

---

## 🚀 Inicio Rápido

### 1. Configurar variables de entorno

```bash
copy .env.example .env
```

Edita `.env` con tus credenciales reales:

```env
# WhatsApp Cloud API (Meta) — REQUERIDO
WA_PHONE_NUMBER_ID=123456789012345
WA_ACCESS_TOKEN=EAABxxxxxxxxxxxx
WA_VERIFY_TOKEN=mi_token_secreto
WA_APP_SECRET=app_secret_de_meta

# OpenAI — REQUERIDO
OPENAI_API_KEY=sk-tu-api-key-aqui

# MCP Server (BD) — se auto-configura en Docker
MCP_SERVER_URL=http://localhost:8002/sse
```

### 2. Levantar con Docker

```bash
docker compose up -d --build
```

### 3. Registrar webhook en Meta

1. Ve a [developers.facebook.com](https://developers.facebook.com) → tu App → WhatsApp → Configuration
2. Callback URL: `https://tu-dominio.com/webhook` (o ngrok)
3. Verify Token: el valor de `WA_VERIFY_TOKEN`
4. Suscribirse a: `messages`

---

## 🏗️ Arquitectura

```
whatsapp_bot.py        # 📡 Webhook + cliente WhatsApp (pywa_async + FastAPI)
evodata_agent.py       # 🤖 Orquestador principal (OpenAI Agents SDK)
file_server.py         # 🌐 Servidor de archivos en puerto 8001
├── services/
│   ├── tts_service.py          # 🗣️ Text-to-Speech (ElevenLabs)
│   └── storage_provider.py     # 💾 Gestión de archivos (Factory/Strategy)
├── tools/
│   ├── visualizer.py           # 📈 Gráficos PNG
│   ├── excel_generator.py      # 📁 Exportación Excel
│   └── calculator.py           # 🧮 Cálculos estadísticos
├── mcp-server/
│   └── server.py               # 🗄️ Acceso PostgreSQL via MCP/SSE
├── utils/
│   ├── logger.py               # 📝 Logging centralizado
│   └── whisper_util.py         # 🎤 Transcripción de audio
└── config.py                   # ⚙️ Configuración centralizada
```

---

## 🌐 Endpoints

### WhatsApp Bot (Puerto 5000)

| Endpoint | Método | Descripción |
|----------|--------|-------------|
| `/webhook` | GET | Verificación de webhook Meta |
| `/webhook` | POST | Recibe mensajes entrantes |
| `/health` | GET | Health check |
| `/docs` | GET | Documentación Swagger UI |

### File Server (Puerto 8001)

| Endpoint | Método | Descripción |
|----------|--------|-------------|
| `/exports/{filename}` | GET | Descarga archivo generado |
| `/exports` | GET | Lista todos los archivos |
| `/health` | GET | Health check |

---

## ⚙️ Variables de Entorno

### Requeridas

| Variable | Descripción |
|----------|-------------|
| `WA_PHONE_NUMBER_ID` | ID del número de teléfono en Meta |
| `WA_ACCESS_TOKEN` | Token de acceso de WhatsApp Cloud API |
| `WA_VERIFY_TOKEN` | Token para verificación del webhook |
| `WA_APP_SECRET` | App Secret para validar firmas |
| `OPENAI_API_KEY` | API key de OpenAI (GPT-4o + Whisper) |

### Opcionales

| Variable | Default | Descripción |
|----------|---------|-------------|
| `ELEVENLABS_API_KEY` | `""` | Para respuestas de voz TTS |
| `ENABLE_VOICE_RESPONSES` | `false` | Activar respuestas de voz |
| `WEBHOOK_SERVER_PORT` | `5000` | Puerto del bot |
| `FILE_SERVER_PORT` | `8001` | Puerto del file server |
| `LOG_LEVEL` | `INFO` | Nivel de logging |
| `STORAGE_SAVE_FILES` | `true` | Conservar archivos exportados |

---

## 🔒 Seguridad

- ✅ Validación de firma HMAC en cada webhook (pywa_async)
- ✅ Solo SELECT permitido en consultas SQL
- ✅ Timeouts configurables en consultas y respuestas
- ✅ Credenciales vía variables de entorno (nunca hardcodeadas)

---

## 📝 Logs

```
logs/
├── WhatsAppBot.log      # Webhook y mensajes
├── EvoDataAgent.log     # Lógica del agente
├── TTSService.log       # Text-to-Speech
└── MCPManager.log       # Conexión a base de datos
```

---

## 📄 Licencia

Proyecto personal de portafolio — 2024–2026

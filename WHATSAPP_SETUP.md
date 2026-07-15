# 📖 Guía: Cómo obtener tus credenciales de WhatsApp Cloud API

Para que el bot funcione, necesitas 4 valores clave de tu panel de **Meta for Developers**. Sigue estos pasos detallados:

---

## 1. Crear tu App de Business
1. Ve a [developers.facebook.com](https://developers.facebook.com/) e inicia sesión.
2. Haz clic en **"Mis apps"** y luego en **"Crear app"**.
3. Selecciona el tipo de app: **"Otro"** → Siguiente → **"Negocios"** (Business) → Siguiente.
4. Dale un nombre (ej: "EvoDataAgent") y asocia una cuenta de administrador comercial (Business Account).
5. En el Panel de la App, busca **WhatsApp** y haz clic en **Configurar**.

---

## 2. Obtener `WA_PHONE_NUMBER_ID`
1. En el menú lateral izquierdo, ve a **WhatsApp** → **Configuración de la API**.
2. En la sección "Envía y recibe mensajes", verás un número de teléfono de prueba (o el tuyo si ya lo agregaste).
3. Justo debajo del número, copia el **Identificador de número de teléfono** (este es tu `WA_PHONE_NUMBER_ID`).

---

## 3. Obtener `WA_APP_SECRET`
1. En el menú lateral izquierdo, ve a **Configuración** → **Información básica**.
2. Verás el "Identificador de la app" y la **Clave secreta de la app**.
3. Haz clic en el botón "Mostrar" para ver la clave y cópiala (este es tu `WA_APP_SECRET`).

---

## 4. Generar `WA_ACCESS_TOKEN` (Permanente)
> [!IMPORTANT]
> El token que aparece en "Configuración de la API" es **temporal** (dura 24h). Para el bot, necesitas uno **permanente**.

1. Ve a la **Configuración del negocio** (Business Settings) en [business.facebook.com/settings](https://business.facebook.com/settings/).
2. En el menú izquierdo, ve a **Usuarios** → **Usuarios del sistema**.
3. Haz clic en **Agregar**, ponle nombre "AgentUser" y elige el rol **Administrador**.
4. Haz clic en **Asignar activos** → Selecciona tu App → Activa **Control total** → Guardar cambios.
5. Haz clic en **Generar nuevo token**:
   - Selecciona tu App.
   - En "Vigencia del token", elige **Sin vencimiento** (Never).
   - En la lista de permisos, MARCA solamente:
     - `whatsapp_business_messaging`
     - `whatsapp_business_management`
6. Haz clic en **Generar token**, cópialo y guárdalo (este es tu `WA_ACCESS_TOKEN`).

---

## 5. Configurar `WA_VERIFY_TOKEN` y Webhook
1. El `WA_VERIFY_TOKEN` lo inventas tú en el `.env` (ej: `mi_secreto_123`).
2. Una vez que tu bot esté corriendo y expuesto con ngrok (ej: `https://xxxx.ngrok.io`):
3. En el panel de Meta, ve a **WhatsApp** → **Configuración**.
4. Haz clic en **Editar** en la sección de Webhooks:
   - **URL de confirmación:** `https://tu-url.ngrok.io/webhook`
   - **Identificador de verificación:** tu `WA_VERIFY_TOKEN`.
5. Haz clic en **Verificar y guardar**.
6. Finalmente, haz clic en **Administrar** (junto a Webhook) y **Suscríbete** al webhook de `messages`.

---

## Resumen del `.env`
Copia los valores obtenidos aquí:
```env
WA_PHONE_NUMBER_ID=  # (Paso 2)
WA_APP_SECRET=       # (Paso 3)
WA_ACCESS_TOKEN=     # (Paso 4)
WA_VERIFY_TOKEN=     # (Paso 5 - inventado por ti)
```

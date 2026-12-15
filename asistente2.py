import os
import io
import tkinter as tk
import keyboard

# pyrefly: ignore [missing-import]
from PIL import ImageGrab

from google import genai
from google.genai import types


# ============================================================
# CONFIGURACIÓN DE API KEYS
# ============================================================
#
# RECOMENDADO:
#
# En PowerShell:
#

#
# También puedes colocarlas directamente aquí, pero NO
# compartas el archivo si contiene las claves.
# ============================================================



GEMINI_API_KEYS = [
    "tu_api_key_1",
    "tu_api_key_2",


]



# ============================================================
# VALIDAR API KEYS
# ============================================================

GEMINI_API_KEYS = [
    key for key in GEMINI_API_KEYS
    if key
]


if not GEMINI_API_KEYS:

    raise ValueError(
        "No se encontró ninguna API key de Gemini.\n"
        "Configura GEMINI_API_KEY_1 y GEMINI_API_KEY_2."
    )


print(
    f"[+] API keys configuradas: "
    f"{len(GEMINI_API_KEYS)}"
)


# ============================================================
# CLIENTES GEMINI
# ============================================================

CLIENTES = [
    genai.Client(api_key=api_key)
    for api_key in GEMINI_API_KEYS
]


# ============================================================
# MODELOS
# ============================================================

MODELOS = [

    "gemini-3.1-flash-lite",

    "gemini-3.8-flash",

    "gemini-3.7-flash",

    "gemini-3.6-flash",

    "gemini-3.5-flash",

    "gemini-3.1-pro-preview",

]


# ============================================================
# FUNCIÓN PARA DETECTAR ERROR DE CUOTA
# ============================================================

def es_error_de_cuota(error):
    """
    Determina si el error parece estar relacionado con:
    - límite de solicitudes
    - cuota
    - rate limit
    - recurso agotado
    - demasiadas solicitudes
    """

    mensaje = str(error).lower()

    palabras_cuota = [

        "429",

        "quota",

        "rate limit",

        "rate_limit",

        "resource exhausted",

        "too many requests",

        "limit exceeded",

        "exceeded",

        "quota exceeded",

    ]

    return any(
        palabra in mensaje
        for palabra in palabras_cuota
    )


# ============================================================
# FUNCIÓN PARA DETECTAR ERROR DE MODELO
# ============================================================

def es_error_modelo(error):
    """
    Detecta errores como:
    - modelo inexistente
    - modelo no soportado
    """

    mensaje = str(error).lower()

    palabras_modelo = [

        "404",

        "not_found",

        "not found",

        "model is not found",

        "is not supported",

        "unsupported",

    ]

    return any(
        palabra in mensaje
        for palabra in palabras_modelo
    )


# ============================================================
# MOSTRAR RESPUESTA
# ============================================================

def mostrar_respuesta(texto):

    root = tk.Tk()

    root.title("")

    # Siempre encima
    root.attributes(
        "-topmost",
        True
    )

    # Sin bordes
    root.overrideredirect(
        True
    )

    # Color transparente
    color_transparente = "#add123"

    root.wm_attributes(
        "-transparentcolor",
        color_transparente
    )

    frame = tk.Frame(
        root,
        borderwidth=0,
        bg=color_transparente
    )

    frame.pack(
        fill="both",
        expand=True
    )

    # --------------------------------------------------------
    # TEXTO
    # --------------------------------------------------------

    lbl = tk.Label(
        frame,
        text=texto,
        bg=color_transparente,
        fg="black",
        font=("Arial", 8, "bold")
    )

    lbl.pack(
        padx=0,
        pady=0
    )

    # --------------------------------------------------------
    # CALCULAR TAMAÑO
    # --------------------------------------------------------

    root.update_idletasks()

    ancho_real = root.winfo_width()

    alto_real = root.winfo_height()

    # --------------------------------------------------------
    # POSICIÓN
    # --------------------------------------------------------

    x = 10

    y = (
        int(root.winfo_screenheight())
        - alto_real
        - 50
    )

    root.geometry(
        f"+{x}+{y}"
    )

    # --------------------------------------------------------
    # CERRAR CON CLICK
    # --------------------------------------------------------

    root.bind(
        "<Button-1>",
        lambda e: root.destroy()
    )

    # --------------------------------------------------------
    # CERRAR AUTOMÁTICAMENTE
    # --------------------------------------------------------

    root.after(
        2000,
        root.destroy
    )

    root.mainloop()


# ============================================================
# PROCESAR CAPTURA
# ============================================================

def procesar_captura():

    print()
    print(
        "=================================================="
    )

    print(
        "[+] Procesando captura con Gemini..."
    )

    print(
        "=================================================="
    )

    try:

        # ====================================================
        # 1. CAPTURAR PANTALLA
        # ====================================================

        captura = ImageGrab.grab()

        print(
            "[+] Captura realizada."
        )

        # ====================================================
        # 2. CONVERTIR A PNG
        # ====================================================

        buffered = io.BytesIO()

        captura.save(
            buffered,
            format="PNG"
        )

        imagen_bytes = (
            buffered.getvalue()
        )

        print(
            f"[+] Imagen preparada: "
            f"{len(imagen_bytes):,} bytes"
        )

        # ====================================================
        # 3. PROMPT
        # ====================================================

        prompt = (

            "Resuelve la pregunta que aparece en la imagen. "

            "Si es una pregunta de opción múltiple, "

            "responde ÚNICAMENTE con la letra de la opción "

            "correcta. "

            "Puede ser A, B, C o D. "

            "No añadas explicaciones. "

            "No escribas razonamientos. "

            "Responde únicamente con la letra."

        )

        # ====================================================
        # 4. VARIABLES
        # ====================================================

        respuesta = None

        modelo_usado = None

        api_key_usada = None

        # ====================================================
        # 5. PROBAR API KEYS
        # ====================================================

        for indice_key, cliente in enumerate(CLIENTES):

            print()
            print(
                "=================================================="
            )

            print(
                f"[+] USANDO API KEY #{indice_key + 1}"
            )

            print(
                "=================================================="
            )

            # ------------------------------------------------
            # PROBAR MODELOS CON ESTA API KEY
            # ------------------------------------------------

            for modelo in MODELOS:

                print()
                print(
                    f"[+] Intentando modelo: {modelo}"
                )

                try:

                    respuesta = (
                        cliente.models.generate_content(

                            model=modelo,

                            contents=[

                                types.Part.from_bytes(

                                    data=imagen_bytes,

                                    mime_type="image/png"

                                ),

                                prompt

                            ],

                            config=(
                                types.GenerateContentConfig(

                                    temperature=0,

                                    max_output_tokens=100

                                )
                            )
                        )
                    )

                    # ========================================
                    # VERIFICAR RESPUESTA
                    # ========================================

                    if respuesta and respuesta.text:

                        modelo_usado = modelo

                        api_key_usada = (
                            indice_key + 1
                        )

                        print()
                        print(
                            "=================================================="
                        )

                        print(
                            "[+] RESPUESTA OBTENIDA"
                        )

                        print(
                            "=================================================="
                        )

                        print(
                            f"[+] API key: "
                            f"#{api_key_usada}"
                        )

                        print(
                            f"[+] Modelo: "
                            f"{modelo_usado}"
                        )

                        print(
                            "=================================================="
                        )

                        break

                    else:

                        print(
                            f"[!] {modelo} "
                            "no devolvió texto."
                        )

                # ============================================
                # ERROR
                # ============================================

                except Exception as e:

                    print()
                    print(
                        f"[!] Error con {modelo}:"
                    )

                    print(
                        f"    {e}"
                    )

                    # ========================================
                    # ¿ERROR DE CUOTA?
                    # ========================================

                    if es_error_de_cuota(e):

                        print()
                        print(
                            "[!] Límite/cuota detectado."
                        )

                        # ------------------------------------
                        # SI EXISTE OTRA API KEY
                        # ------------------------------------

                        if (
                            indice_key
                            < len(CLIENTES) - 1
                        ):

                            print(
                                "[+] Cambiando a la "
                                "siguiente API key..."
                            )

                            # Salir del ciclo de modelos
                            # y pasar a la siguiente API key.

                            break

                        else:

                            print(
                                "[!] Todas las API keys "
                                "han alcanzado su límite."
                            )

                            continue

                    # ========================================
                    # ERROR DE MODELO
                    # ========================================

                    elif es_error_modelo(e):

                        print(
                            "[!] Modelo no disponible "
                            "o no soportado."
                        )

                        print(
                            "[+] Probando siguiente modelo..."
                        )

                    # ========================================
                    # OTRO ERROR
                    # ========================================

                    else:

                        print(
                            "[+] Probando siguiente modelo..."
                        )

            # =================================================
            # SI YA TENEMOS RESPUESTA
            # =================================================

            if respuesta and respuesta.text:

                break

        # ====================================================
        # 6. VERIFICAR RESULTADO
        # ====================================================

        if respuesta and respuesta.text:

            texto_respuesta = (
                respuesta.text
                .strip()
                .upper()
            )

            print()
            print(
                "=================================================="
            )

            print(
                f"[+] RESPUESTA: "
                f"{texto_respuesta}"
            )

            print(
                f"[+] API KEY UTILIZADA: "
                f"#{api_key_usada}"
            )

            print(
                f"[+] MODELO UTILIZADO: "
                f"{modelo_usado}"
            )

            print(
                "=================================================="
            )

            mostrar_respuesta(
                texto_respuesta
            )

        else:

            print()
            print(
                "[!] Ningún modelo pudo responder."
            )

            mostrar_respuesta(
                "SIN RESPUESTA"
            )

    except Exception as e:

        print()
        print(
            f"[!] Error general: {e}"
        )

        mostrar_respuesta(
            "ERROR GEMINI"
        )


# ============================================================
# INICIO
# ============================================================

print(
    "=================================================="
)

print(
    " ASISTENTE GEMINI INICIADO "
)

print(
    "=================================================="
)

print(
    "-> Presiona 'Ctrl + X' para capturar y preguntar."
)

print(
    "-> Presiona 'Esc' para cerrar el programa."
)

print(
    "=================================================="
)


# ============================================================
# ATAJO
# ============================================================

keyboard.add_hotkey(
    "x",
    procesar_captura
)


# ============================================================
# ESPERAR ESC
# ============================================================

keyboard.wait(
    "esc"
)
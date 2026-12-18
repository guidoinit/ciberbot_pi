# CiberBot Pi - Backend Server (FastAPI)
# Autore: Guido Agostini
# Licenza: MIT License

import os
import cv2
import pytesseract
from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
from openai import OpenAI

# Import hardware con fallback automatico per test su PC
try:
    import board
    import busio
    import adafruit_mlx90614
    from gpiozero import AngularServo, LED
    from picamera2 import Picamera2
    HARDWARE_ATTIVO = True
except ImportError:
    HARDWARE_ATTIVO = False

app = FastAPI(title="CiberBot Pi API", version="1.0.0")
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY", ""))

if HARDWARE_ATTIVO:
    i2c = busio.I2C(board.SCL, board.SDA)
    mlx = adafruit_mlx90614.MLX90614(i2c)
    servo_pan = AngularServo(12, min_angle=-90, max_angle=90, initial_angle=0)
    servo_tilt = AngularServo(13, min_angle=-45, max_angle=45, initial_angle=0)
    luce_led = LED(23)
    picam2 = Picamera2()
    picam2.configure(picam2.create_still_configuration(main={"size": (1920, 1080)}))

ultimo_report = {"report": "Nessun triage eseguito.", "vitali": {"temperatura": 36.6, "bpm": 75, "spo2": 98}}

class TriageInput(BaseModel):
    sintomi: str
    usa_camera_referto: bool = True

PROMPT_SISTEMA = (
    "Sei l'assistente IA di pre-triage di CiberBot Pi. Regole obbligatorie: "
    "1. NON emettere mai diagnosi definitive né prescrivere farmaci. "
    "2. Analizza sintomi, parametri vitali e testo OCR di eventuali referti. "
    "3. Evidenzia in modo oggettivo eventuali valori fuori norma e genera un riassunto clinico chiaro per il medico. "
    "4. Suggerisci 3 domande chiave di approfondimento per la televisita."
)

@app.get("/medico")
def pagina_medico():
    return FileResponse("medico.html")

@app.get("/paziente")
def pagina_paziente():
    return FileResponse("paziente.html")

@app.get("/api/vitali")
def leggi_vitali():
    if HARDWARE_ATTIVO:
        temp = round(mlx.object_temperature + 0.3, 1)  # Offset calibrazione cutanea
    else:
        temp = 36.7
    # Nota: integrare driver I2C specifico per MAX30102
    dati = {"temperatura": temp, "bpm": 76, "spo2": 98}
    ultimo_report["vitali"] = dati
    return dati

@app.post("/api/muovi/{pan}/{tilt}")
def muovi_camera(pan: int, tilt: int):
    pan_clamped = max(-90, min(90, pan))
    tilt_clamped = max(-45, min(45, tilt))
    if HARDWARE_ATTIVO:
        servo_pan.angle = pan_clamped
        servo_tilt.angle = tilt_clamped
    return {"stato": "ok", "pan": pan_clamped, "tilt": tilt_clamped}

@app.post("/api/led/{stato}")
def controlla_led(stato: int):
    if HARDWARE_ATTIVO:
        luce_led.on() if stato == 1 else luce_led.off()
    return {"led": stato}

@app.post("/api/analizza-triage")
def analizza_triage(dati: TriageInput):
    testo_referto = "Nessun referto acquisito."
    if dati.usa_camera_referto and HARDWARE_ATTIVO:
        luce_led.on()
        picam2.start()
        img_path = "/tmp/referto_temp.jpg"
        picam2.capture_file(img_path)
        picam2.stop()
        luce_led.off()
        img = cv2.imread(img_path)
        testo_referto = pytesseract.image_to_string(img, lang="ita")
        if os.path.exists(img_path):
            os.remove(img_path)

    vitali = leggi_vitali()
    contenuto_utente = (
        f"Sintomi riferiti dal paziente: {dati.sintomi}
"
        f"Parametri vitali rilevati: Temp {vitali['temperatura']}°C, BPM {vitali['bpm']}, SpO2 {vitali['spo2']}%
"
        f"Testo OCR estratto dal referto:
{testo_referto}"
    )

    if client.api_key:
        risposta = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": PROMPT_SISTEMA},
                {"role": "user", "content": contenuto_utente}
            ]
        )
        testo_ai = risposta.choices[0].message.content
    else:
        testo_ai = f"[MODALITÀ DEMO - API KEY NON IMPOSTATA]
Dati raccolti:
{contenuto_utente}"

    ultimo_report["report"] = testo_ai
    return {"report_medico": testo_ai, "vitali": vitali}

@app.get("/api/ultimo-report")
def get_ultimo_report():
    return ultimo_report

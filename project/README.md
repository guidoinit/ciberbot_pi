# CiberBot Pi 🩺🤖
[![License: MIT](https://img.shields.io/badge/Software_License-MIT-blue.svg)](LICENSE)
[![License: CERN-OHL-P v2](https://img.shields.io/badge/Hardware_License-CERN--OHL--P--v2-green.svg)](LICENSE)
[![Platform: Raspberry Pi 5](https://img.shields.io/badge/Platform-Raspberry%20Pi%205-red.svg)](https://www.raspberrypi.com/)

**Assistente Robotico Open Source per Pre-Triage IA, Lettura Referti e Telemedicina su Raspberry Pi**  
*Open Source Robotic Assistant for AI Pre-Triage, Lab Report Reading & Telemedicine on Raspberry Pi*

**Autore / Author:** Guido Agostini  
**Anno / Year:** 2026

---

## 📋 Panoramica / Overview

**CiberBot Pi** è una stazione diagnostica modulare open source basata su **Raspberry Pi 5** progettata per assistere paziente e medico in due fasi:
1. **Pre-Triage Automatizzato con IA:** Rilevazione parametri vitali (temperatura senza contatto, battito cardiaco, SpO2) e scansione OCR dei referti cartacei con sintesi clinica per il medico.
2. **Tele-Visita Remota:** Streaming video/audio WebRTC a bassa latenza e controllo remoto della telecamera motorizzata Pan-Tilt.

---

## 📂 Struttura del Repository / Repository Structure

```text
ciberbot-pi/
├── README.md                 # Documentazione principale / Main documentation
├── LICENSE                   # Licenza doppia Open Source (MIT + CERN-OHL-P v2)
├── requirements.txt          # Dipendenze Python / Python dependencies
├── hardware/
│   ├── ciberbot_enclosure.scad # Modello CAD 3D parametrico OpenSCAD
│   └── BOM_and_Pinout.md     # Lista componenti e schema collegamenti GPIO
└── software/
    ├── server.py             # Backend FastAPI (Sensori, Pan-Tilt, OCR, IA)
    ├── medico.html           # Dashboard WebRTC per il medico remoto
    └── paziente.html         # Interfaccia touch semplificata per il paziente
```

---

## 🛠️ Hardware Necessario / Hardware Requirements

* **SBC:** Raspberry Pi 5 (8GB RAM) + Active Cooler + Alimentatore 27W USB-C
* **Visione:** Raspberry Pi Camera Module 3 (12MP Autofocus) + Cavo FPC 22-15 pin
* **Movimento:** Staffa Pan-Tilt 2 assi + 2x Servomotori MG90S (ingranaggi in metallo)
* **Sensori I2C:** Termometro IR `MLX90614` + Pulsossimetro `MAX30102`
* **Interfaccia:** Display Touchscreen IPS 7" + Vivavoce USB con cancellazione eco (AEC)
* **Illuminazione & Protezione:** Anello 8 LED 5V, transistor NPN 2N2222, condensatore 470µF/16V

---

## 🚀 Installazione Rapida / Quick Start

1. **Abilitare bus I2C e installare dipendenze di sistema su Raspberry Pi OS (64-bit):**
   ```bash
   sudo raspi-config nonint do_i2c 0
   sudo apt update && sudo apt install -y python3-pip python3-opencv tesseract-ocr tesseract-ocr-ita i2c-tools
   ```

2. **Installare le librerie Python:**
   ```bash
   pip3 install -r requirements.txt --break-system-packages
   ```

3. **Configurare la chiave API per l'IA e avviare il server:**
   ```bash
   export OPENAI_API_KEY="la-tua-chiave-api"
   cd software
   uvicorn server:app --host 0.0.0.0 --port 8000
   ```

4. **Accedere alle interfacce web:**
   * **Schermo Paziente:** `http://localhost:8000/paziente`
   * **Console Medico Remoto:** `http://<IP-RASPBERRY>:8000/medico`

---

## 📜 Licenza Open Source / Open Source License

Copyright © 2026 **Guido Agostini**.

* **Software (`software/*`):** Rilasciato sotto **Licenza MIT**.
* **Hardware & Modelli 3D (`hardware/*`):** Rilasciato sotto **CERN Open Hardware Licence Version 2 - Permissive (CERN-OHL-P v2)**.

---

## ⚠️ Disclaimer Medico / Medical Disclaimer
*This project is for informational, educational, and prototyping purposes only. For medical advice, diagnosis, or clinical treatment, consult a qualified healthcare professional. Commercial clinical deployment requires CE Medical Device certification (EU MDR 2017/745) and EU AI Act compliance.*

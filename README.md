# CiberBot Pi 🩺🤖

[![License: MIT](https://img.shields.io/badge/Software_License-MIT-blue.svg)](LICENSE)
[![License: CERN-OHL-P v2](https://img.shields.io/badge/Hardware_License-CERN--OHL--P--v2-green.svg)](LICENSE)
[![Platform: Raspberry Pi 5](https://img.shields.io/badge/Platform-Raspberry%20Pi%205-red.svg)](https://www.raspberrypi.com/)

**Languages / Lingue / Idiomas / Langues:** [🇮🇹 Italiano](#-italiano) • [🇬🇧 English](#-english) • [🇪🇸 Español](#-español) • [🇫🇷 Français](#-français)

**Autore / Author / Autor / Auteur:** Guido Agostini · **Anno / Year / Año / Année:** 2026

---

## 🇮🇹 Italiano

**Assistente Robotico Open Source per Pre-Triage IA, Lettura Referti e Telemedicina su Raspberry Pi**

### 📋 Panoramica

**CiberBot Pi** è una stazione diagnostica modulare open source basata su **Raspberry Pi 5** progettata per assistere paziente e medico in due fasi:
1. **Pre-Triage Automatizzato con IA:** Rilevazione parametri vitali (temperatura senza contatto, battito cardiaco, SpO2) e scansione OCR dei referti cartacei con sintesi clinica per il medico.
2. **Tele-Visita Remota:** Streaming video/audio WebRTC a bassa latenza e controllo remoto della telecamera motorizzata Pan-Tilt.

### 📂 Struttura del Repository

```text
ciberbot_pi/
├── README.md                 # Documentazione principale (IT/EN/ES/FR)
├── LICENSE                   # Licenza doppia Open Source (MIT + CERN-OHL-P v2)
├── CiberBot_Pi_Complete_Multilingual_Guido_Agostini.pdf
└── project/
    ├── LICENSE               # Licenza doppia Open Source (MIT + CERN-OHL-P v2)
    ├── README.md             # Documentazione del progetto
    ├── requirements.txt      # Dipendenze Python
    ├── hardware/
    │   ├── ciberbot_enclosure.scad # Modello CAD 3D parametrico OpenSCAD
    │   └── BOM_and_Pinout.md     # Lista componenti e schema collegamenti GPIO
    └── software/
        ├── server.py         # Backend FastAPI (Sensori, Pan-Tilt, OCR, IA)
        ├── medico.html       # Dashboard WebRTC per il medico remoto
        └── paziente.html     # Interfaccia touch semplificata per il paziente
```

### 🛠️ Hardware Necessario

* **SBC:** Raspberry Pi 5 (8GB RAM) + Active Cooler + Alimentatore 27W USB-C
* **Visione:** Raspberry Pi Camera Module 3 (12MP Autofocus) + Cavo FPC 22-15 pin
* **Movimento:** Staffa Pan-Tilt 2 assi + 2x Servomotori MG90S (ingranaggi in metallo)
* **Sensori I2C:** Termometro IR `MLX90614` + Pulsossimetro `MAX30102`
* **Interfaccia:** Display Touchscreen IPS 7" + Vivavoce USB con cancellazione eco (AEC)
* **Illuminazione & Protezione:** Anello 8 LED 5V, transistor NPN 2N2222, condensatore 470µF/16V

### 🚀 Installazione Rapida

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
   cd project/software
   uvicorn server:app --host 0.0.0.0 --port 8000
   ```

4. **Accedere alle interfacce web:**
   * **Schermo Paziente:** `http://localhost:8000/paziente`
   * **Console Medico Remoto:** `http://<IP-RASPBERRY>:8000/medico`

### 📜 Licenza Open Source

Copyright © 2026 **Guido Agostini**.

* **Software (`software/*`):** Rilasciato sotto **Licenza MIT**.
* **Hardware & Modelli 3D (`hardware/*`):** Rilasciato sotto **CERN Open Hardware Licence Version 2 - Permissive (CERN-OHL-P v2)**.

### ⚠️ Disclaimer Medico

*Questo progetto è destinato esclusivamente a scopi informativi, educativi e di prototipazione. Per consigli medici, diagnosi o trattamenti clinici, consultare un professionista sanitario qualificato. L'impiego clinico commerciale richiede la certificazione di Dispositivo Medico CE (MDR 2017/745 UE) e la conformità all'AI Act UE.*

---

## 🇬🇧 English

**Open Source Robotic Assistant for AI Pre-Triage, Lab Report Reading & Telemedicine on Raspberry Pi**

### 📋 Overview

**CiberBot Pi** is an open-source modular diagnostic station based on **Raspberry Pi 5**, designed to assist patients and physicians in two stages:
1. **AI-Assisted Automated Pre-Triage:** Vital sign detection (contactless temperature, heart rate, SpO2) and OCR scanning of paper medical reports with a clinical summary for the physician.
2. **Remote Tele-Visit:** Low-latency WebRTC video/audio streaming and remote control of the Pan-Tilt motorized camera.

### 📂 Repository Structure

```text
ciberbot_pi/
├── README.md                 # Main documentation (IT/EN/ES/FR)
├── LICENSE                   # Open Source dual license (MIT + CERN-OHL-P v2)
├── CiberBot_Pi_Complete_Multilingual_Guido_Agostini.pdf
└── project/
    ├── LICENSE               # Open Source dual license (MIT + CERN-OHL-P v2)
    ├── README.md             # Project documentation
    ├── requirements.txt      # Python dependencies
    ├── hardware/
    │   ├── ciberbot_enclosure.scad # Parametric 3D CAD model (OpenSCAD)
    │   └── BOM_and_Pinout.md     # Bill of materials and GPIO wiring diagram
    └── software/
        ├── server.py         # FastAPI backend (Sensors, Pan-Tilt, OCR, AI)
        ├── medico.html       # WebRTC dashboard for the remote physician
        └── paziente.html     # Simplified touch interface for the patient
```

### 🛠️ Hardware Requirements

* **SBC:** Raspberry Pi 5 (8GB RAM) + Active Cooler + 27W USB-C Power Supply
* **Vision:** Raspberry Pi Camera Module 3 (12MP Autofocus) + 22-15 pin FPC cable
* **Motion:** 2-axis Pan-Tilt bracket + 2x MG90S servos (metal gears)
* **I2C Sensors:** IR thermometer `MLX90614` + pulse oximeter `MAX30102`
* **Interface:** 7" IPS Touchscreen display + USB speakerphone with echo cancellation (AEC)
* **Lighting & Protection:** 8-LED 5V ring, NPN 2N2222 transistor, 470µF/16V capacitor

### 🚀 Quick Start

1. **Enable the I2C bus and install system dependencies on Raspberry Pi OS (64-bit):**
   ```bash
   sudo raspi-config nonint do_i2c 0
   sudo apt update && sudo apt install -y python3-pip python3-opencv tesseract-ocr tesseract-ocr-ita i2c-tools
   ```

2. **Install the Python libraries:**
   ```bash
   pip3 install -r requirements.txt --break-system-packages
   ```

3. **Configure the AI API key and start the server:**
   ```bash
   export OPENAI_API_KEY="your-api-key"
   cd project/software
   uvicorn server:app --host 0.0.0.0 --port 8000
   ```

4. **Access the web interfaces:**
   * **Patient Screen:** `http://localhost:8000/paziente`
   * **Remote Physician Console:** `http://<RASPBERRY-IP>:8000/medico`

### 📜 Open Source License

Copyright © 2026 **Guido Agostini**.

* **Software (`software/*`):** Released under the **MIT License**.
* **Hardware & 3D Models (`hardware/*`):** Released under the **CERN Open Hardware Licence Version 2 - Permissive (CERN-OHL-P v2)**.

### ⚠️ Medical Disclaimer

*This project is for informational, educational, and prototyping purposes only. For medical advice, diagnosis, or clinical treatment, consult a qualified healthcare professional. Commercial clinical deployment requires CE Medical Device certification (EU MDR 2017/745) and EU AI Act compliance.*

---

## 🇪🇸 Español

**Asistente Robótico Open Source para Pre-Triaje con IA, Lectura de Informes y Telemedicina en Raspberry Pi**

### 📋 Descripción General

**CiberBot Pi** es una estación diagnóstica modular de código abierto basada en **Raspberry Pi 5**, diseñada para asistir al paciente y al médico en dos fases:
1. **Pre-Triaje Automatizado con IA:** Detección de constantes vitales (temperatura sin contacto, frecuencia cardíaca, SpO2) y escaneo OCR de informes médicos en papel con síntesis clínica para el médico.
2. **Teleconsulta Remota:** Streaming de vídeo/audio WebRTC de baja latencia y control remoto de la cámara motorizada Pan-Tilt.

### 📂 Estructura del Repositorio

```text
ciberbot_pi/
├── README.md                 # Documentación principal (IT/EN/ES/FR)
├── LICENSE                   # Licencia doble Open Source (MIT + CERN-OHL-P v2)
├── CiberBot_Pi_Complete_Multilingual_Guido_Agostini.pdf
└── project/
    ├── LICENSE               # Licencia doble Open Source (MIT + CERN-OHL-P v2)
    ├── README.md             # Documentación del proyecto
    ├── requirements.txt      # Dependencias Python
    ├── hardware/
    │   ├── ciberbot_enclosure.scad # Modelo CAD 3D paramétrico OpenSCAD
    │   └── BOM_and_Pinout.md     # Lista de componentes y esquema de conexiones GPIO
    └── software/
        ├── server.py         # Backend FastAPI (Sensores, Pan-Tilt, OCR, IA)
        ├── medico.html       # Panel WebRTC para el médico remoto
        └── paziente.html     # Interfaz táctil simplificada para el paciente
```

### 🛠️ Hardware Necesario

* **SBC:** Raspberry Pi 5 (8 GB de RAM) + Active Cooler + Fuente de alimentación USB-C de 27 W
* **Visión:** Raspberry Pi Camera Module 3 (12 MP Autofocus) + Cable FPC 22-15 pines
* **Movimiento:** Soporte Pan-Tilt de 2 ejes + 2x Servomotores MG90S (engranajes metálicos)
* **Sensores I2C:** Termómetro IR `MLX90614` + Pulsioxímetro `MAX30102`
* **Interfaz:** Pantalla táctil IPS de 7" + Altavoz USB con cancelación de eco (AEC)
* **Iluminación y Protección:** Anillo de 8 LED 5V, transistor NPN 2N2222, condensador 470µF/16V

### 🚀 Inicio Rápido

1. **Habilitar el bus I2C e instalar las dependencias del sistema en Raspberry Pi OS (64 bits):**
   ```bash
   sudo raspi-config nonint do_i2c 0
   sudo apt update && sudo apt install -y python3-pip python3-opencv tesseract-ocr tesseract-ocr-ita i2c-tools
   ```

2. **Instalar las bibliotecas de Python:**
   ```bash
   pip3 install -r requirements.txt --break-system-packages
   ```

3. **Configurar la clave API para la IA e iniciar el servidor:**
   ```bash
   export OPENAI_API_KEY="tu-clave-api"
   cd project/software
   uvicorn server:app --host 0.0.0.0 --port 8000
   ```

4. **Acceder a las interfaces web:**
   * **Pantalla del Paciente:** `http://localhost:8000/paziente`
   * **Consola del Médico Remoto:** `http://<IP-RASPBERRY>:8000/medico`

### 📜 Licencia Open Source

Copyright © 2026 **Guido Agostini**.

* **Software (`software/*`):** Publicado bajo **Licencia MIT**.
* **Hardware y Modelos 3D (`hardware/*`):** Publicado bajo **CERN Open Hardware Licence Version 2 - Permissive (CERN-OHL-P v2)**.

### ⚠️ Aviso Médico

*Este proyecto tiene fines exclusivamente informativos, educativos y de prototipado. Para consejos médicos, diagnósticos o tratamientos clínicos, consulte a un profesional sanitario cualificado. El despliegue clínico comercial requiere la certificación de Producto Sanitario CE (MDR 2017/745 UE) y la conformidad con el Reglamento de IA de la UE (EU AI Act).*

---

## 🇫🇷 Français

**Assistant Robotique Open Source pour Pré-Triage IA, Lecture de Comptes Rendus et Télémédecine sur Raspberry Pi**

### 📋 Présentation Générale

**CiberBot Pi** est une station diagnostique modulaire open source basée sur **Raspberry Pi 5**, conçue pour assister le patient et le médecin en deux étapes :
1. **Pré-Triage Automatisé par IA :** Détection des paramètres vitaux (température sans contact, fréquence cardiaque, SpO2) et numérisation OCR des comptes rendus papier avec une synthèse clinique destinée au médecin.
2. **Téléconsultation à Distance :** Streaming vidéo/audio WebRTC à faible latence et contrôle à distance de la caméra motorisée Pan-Tilt.

### 📂 Structure du Dépôt

```text
ciberbot_pi/
├── README.md                 # Documentation principale (IT/EN/ES/FR)
├── LICENSE                   # Licence double Open Source (MIT + CERN-OHL-P v2)
├── CiberBot_Pi_Complete_Multilingual_Guido_Agostini.pdf
└── project/
    ├── LICENSE               # Licence double Open Source (MIT + CERN-OHL-P v2)
    ├── README.md             # Documentation du projet
    ├── requirements.txt      # Dépendances Python
    ├── hardware/
    │   ├── ciberbot_enclosure.scad # Modèle CAO 3D paramétrique OpenSCAD
    │   └── BOM_and_Pinout.md     # Liste des composants et schéma de câblage GPIO
    └── software/
        ├── server.py         # Backend FastAPI (Capteurs, Pan-Tilt, OCR, IA)
        ├── medico.html       # Tableau de bord WebRTC pour le médecin à distance
        └── paziente.html     # Interface tactile simplifiée pour le patient
```

### 🛠️ Matériel Requis

* **SBC :** Raspberry Pi 5 (8 Go de RAM) + Active Cooler + Alimentation USB-C 27 W
* **Vision :** Raspberry Pi Camera Module 3 (12 MP Autofocus) + Câble FPC 22-15 broches
* **Mouvement :** Support Pan-Tilt 2 axes + 2x Servomoteurs MG90S (engrenages métalliques)
* **Capteurs I2C :** Thermomètre IR `MLX90614` + Oxymètre de pouls `MAX30102`
* **Interface :** Écran tactile IPS 7" + Haut-parleur USB avec annulation d'écho (AEC)
* **Éclairage et Protection :** Anneau de 8 LED 5V, transistor NPN 2N2222, condensateur 470µF/16V

### 🚀 Démarrage Rapide

1. **Activer le bus I2C et installer les dépendances système sur Raspberry Pi OS (64 bits) :**
   ```bash
   sudo raspi-config nonint do_i2c 0
   sudo apt update && sudo apt install -y python3-pip python3-opencv tesseract-ocr tesseract-ocr-ita i2c-tools
   ```

2. **Installer les bibliothèques Python :**
   ```bash
   pip3 install -r requirements.txt --break-system-packages
   ```

3. **Configurer la clé API pour l'IA et démarrer le serveur :**
   ```bash
   export OPENAI_API_KEY="ta-cle-api"
   cd project/software
   uvicorn server:app --host 0.0.0.0 --port 8000
   ```

4. **Accéder aux interfaces web :**
   * **Écran Patient :** `http://localhost:8000/paziente`
   * **Console du Médecin à Distance :** `http://<IP-RASPBERRY>:8000/medico`

### 📜 Licence Open Source

Copyright © 2026 **Guido Agostini**.

* **Logiciel (`software/*`) :** Publié sous **Licence MIT**.
* **Matériel et Modèles 3D (`hardware/*`) :** Publiés sous **CERN Open Hardware Licence Version 2 - Permissive (CERN-OHL-P v2)**.

### ⚠️ Avertissement Médical

*Ce projet est destiné uniquement à des fins d'information, d'éducation et de prototypage. Pour tout conseil médical, diagnostic ou traitement clinique, veuillez consulter un professionnel de santé qualifié. Le déploiement clinique commercial nécessite la certification de Dispositif Médical CE (Règlement UE MDR 2017/745) et la conformité au Règlement européen sur l'IA (EU AI Act).*

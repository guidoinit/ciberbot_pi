# Distinta Base Hardware (BOM) e Pinout GPIO — CiberBot Pi
**Autore:** Guido Agostini | **Licenza:** CERN-OHL-P v2

## 1. Lista Componenti (BOM)
| ID | Componente | Specifiche Consigliate | Costo Stimato |
|---|---|---|---|
| 01 | Raspberry Pi 5 | Model B - 8GB RAM + Active Cooler + PSU 27W | € 229,00 |
| 02 | MicroSD | 64GB Classe A2 ad alta velocità | € 15,00 |
| 03 | Fotocamera | Raspberry Pi Camera Module 3 (12MP Autofocus) + Cavo 22-15 pin | € 40,00 |
| 04 | Pan-Tilt | Staffa 2 assi + 2x Servomotori MG90S (ingranaggi metallo) | € 16,00 |
| 05 | Sensore Temp. | Modulo GY-906 (Melexis MLX90614ESF-BAA, I2C) | € 18,00 |
| 06 | Pulsossimetro | Modulo MAX30102 (Frequenza cardiaca + SpO2, I2C) | € 8,00 |
| 07 | Display | Touchscreen Capacitivo 7" IPS | € 65,00 |
| 08 | Audio | Vivavoce USB Conferenza con cancellazione eco (AEC) | € 30,00 |
| 09 | Scocca & Minuteria | Stampa 3D PETG bianco, anello LED 5V, 2N2222, cond. 470µF | € 32,00 |
| | **TOTALE** | **Costo Prototipo Singolo** | **€ 453,00** |

## 2. Schema Collegamenti GPIO (Raspberry Pi 5)
* **MLX90614 (Temp IR):** VIN -> Pin 1 (3.3V) | GND -> Pin 6 | SDA -> Pin 3 (GPIO 2) | SCL -> Pin 5 (GPIO 3)
* **MAX30102 (SpO2/BPM):** VIN -> Pin 17 (3.3V) | GND -> Pin 9 | SDA -> Pin 3 (GPIO 2) | SCL -> Pin 5 (GPIO 3)
* **Servo Pan:** VCC -> Pin 2 (5V + Cond. 470µF) | GND -> Pin 14 | PWM -> Pin 32 (GPIO 12)
* **Servo Tilt:** VCC -> Pin 4 (5V) | GND -> Pin 20 | PWM -> Pin 33 (GPIO 13)
* **Anello LED 5V:** Controllato da Pin 16 (GPIO 23) tramite transistor NPN 2N2222 e resistenza 100Ω

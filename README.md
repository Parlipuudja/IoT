# IoT

*This README.md file is 95% Claude-generated, with human-made adjustments and "What I learned" section*

An IoT card validation and system monitoring platform for Raspberry Pi — featuring an MQTT-based RFID card validator, a TFT stats display, and a bridge service connecting local devices to a remote admin panel.

## Features

- **RFID card validation** — MQTT-based card ID verification against a JSON whitelist with admin registration mode
- **System stats display** — real-time CPU, memory, disk, temperature, and IP on a 1.8" SPI TFT screen (ST7735R)
- **Admin panel bridge** — middleware connecting local MQTT devices to a remote API with caching (60s TTL) and heartbeat monitoring
- **Admin card management** — double-scan admin card to enter registration mode, add/remove cards dynamically with 60s timeout
- **Dockerized deployment** — three containerized services orchestrated with docker-compose

## Tech Stack

| Component | Technology |
|-----------|-----------|
| Language | Python 3.9 |
| Messaging | MQTT (paho-mqtt), Mosquitto broker |
| Display | Adafruit CircuitPython RGB Display, Pillow |
| Hardware | Raspberry Pi, 1.8" ST7735R SPI TFT |
| HTTP | requests |
| GPIO | gpiozero |
| Deployment | Docker, docker-compose |

## Getting Started

```bash
cd IOT/IOT
docker-compose up --build
```

Or run individual services:
```bash
python3 stats.py              # System stats display
python3 validate_card.py      # Basic card validator
python3 rpi_bridge.py         # Admin panel bridge
```

Requires a Raspberry Pi with SPI enabled and a 1.8" TFT display connected.

## Project Structure

```
├── IOT/
│   ├── lamp1.py                    # Hello world test
│   ├── andmebaas1.py               # Basic card validator (hardcoded)
│   └── IOT/                        # Main project
│       ├── stats.py                # TFT system stats display
│       ├── validate_card.py        # MQTT card validator
│       ├── andmebaas2.py           # Advanced validator with admin modes
│       ├── rpi_bridge.py           # MQTT-to-API bridge with caching
│       ├── valid_cards.json        # Card ID whitelist
│       ├── docker-compose.yml      # Multi-service orchestration
│       ├── mosquitto.conf          # MQTT broker config
│       ├── Dockerfile              # Stats display container
│       ├── Dockerfile.validator    # Card validator container
│       ├── Dockerfile.bridge       # Bridge container
│       ├── requirements.txt        # Python dependencies
│       └── instructions.md         # Docker setup guide
│
├── IoT ülesanne 1 - _Kohviveski_.docx   # Assignment documentation
├── IoT ülesanne 2 - _Kajakad_.docx      # Assignment documentation
└── IoT+seadmete+aruande+mall.docx       # Report template
```

## What I Learned

- **IoT is pain** — software, hardware, development and docs - all for a *beeping card reader??* Taught a lot about it all, though. 

# Peaceful Turret 🛡️🤖

An automated face-tracking turret system built with a distributed architecture. This project leverages a Raspberry Pi Zero 2W for high-level computer vision and an STM32 Nucleo for low-level hardware control.


<video src="https://github.com/user-attachments/assets/bd98aa8b-c3d2-45a3-b06e-d1d9dbee4123" 
       controls="controls" 
       muted="muted" 
       autoplay="autoplay" 
       loop="loop" 
       style="max-width: 100%;">
</video>

## 📖 Description
The **Peaceful Turret** is a real-time tracking system designed to identify faces and physically align itself with them. It utilizes a **Pi Zero 2W** to run a MediaPipe-based vision pipeline, providing a live HUD (Heads-Up Display) on an **ILI9341** screen. Tracking coordinates are delegated to an **STM32 Nucleo** via UART, which handles the PWM generation for smooth **MG90s** servo movement.

## 🛠️ Hardware Stack
* **Brain (High-Level):** Raspberry Pi Zero 2W
* **Brain (Low-Level):** STM32 Nucleo (F401RE / compatible)
* **Vision:** Raspberry Pi Camera Module (IMX219)
* **Display:** 2.8" ILI9341 TFT LCD (320x240)
* **Actuator:** MG90s Metal Gear Micro Servo

## 📡 Integration Protocols
* **CSI (Camera Serial Interface):** High-speed capture from the IMX219 sensor.
* **SPI (Serial Peripheral Interface):** Driving the ILI9341 display buffer at 24MHz.
* **UART (Universal Asynchronous Receiver-Transmitter):** Cross-platform communication from Pi (Linux) to STM32 (Bare Metal).
* **PWM (Pulse Width Modulation):** Precision servo angle control (50Hz).

<img src="./photo_2026-05-02_14-03-00.jpg" alt="Turret Build" width="400">

## 💻 Software Stack

### Python (Raspberry Pi)
* **MediaPipe:** Face detection pipeline (CPU optimized with XNNPACK).
* **Picamera2:** Native libcamera-based image capture.
* **NumPy:** Fast 16-bit (RGB565) pixel bit-shifting for display output.
* **Pillow (PIL):** HUD drawing and text overlays.
* **PySerial:** Communication bridge to the microcontroller.

### C++ / Embedded (STM32)
* **STM32CubeMX / IDE:** Hardware abstraction layer (HAL) configuration and project generation.
* **C++:** Firmware logic for command parsing and servo control.
* **UART Interrupts:** Non-blocking reception of angle data.
* **Timers:** Hardware PWM generation.

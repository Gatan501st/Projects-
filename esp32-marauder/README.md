# ESP32 Marauder

A Wi-Fi and Bluetooth security testing tool I built on a breadboard, using an ESP32, a small screen and buttons. It runs the open-source [Marauder firmware](https://github.com/justcallmekoko/ESP32Marauder) by justcallmekoko.

I used it to learn how Wi-Fi and Bluetooth devices behave, and only on my own equipment.

## What it can do

| Type | Examples |
|---|---|
| **Look** | List access points and connected devices, watch packets, capture WPA handshakes |
| **Test** | Fake access points, captive portal, Bluetooth pop-up floods |
| **Defend** | Detect deauthentication attacks and card skimmers |

## Problems I ran into

**Wiring everything on one breadboard.** The screen alone uses several pins, so one loose wire could blank the display or break the menu. Soldering would be more reliable.

**No SD card.** The device couldn't save captures. I streamed them over USB to a computer instead and opened them in Wireshark. Firmware updates also went over USB or the web.

**Deauthentication didn't always work.** Recent ESP32 software blocks those packets unless the firmware is patched, so whether it works depends on the build. I tested against my own access point instead of assuming.

## Use it legally

Disrupting or impersonating a network you don't own is illegal in most countries. Only test equipment that's yours, or that you have written permission to test.

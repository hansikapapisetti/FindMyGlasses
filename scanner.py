import asyncio
from bleak import BleakScanner

TARGET_NAME = "Glasses-Tracker"
best_rssi = -999

def detection_callback(device, advertisement_data):
    global best_rssi

    if device.name == TARGET_NAME:
        rssi = advertisement_data.rssi

        if rssi > best_rssi:
            best_rssi = rssi

        if rssi > -70:
            distance = "🟢 Very Close"
        elif rssi > -80:
            distance = "🟡 Nearby"
        elif rssi > -90:
            distance = "🟠 Far"
        else:
            distance = "🔴 Very Far"

        print(f"RSSI: {rssi:4d}   Best: {best_rssi:4d}   {distance}")

async def main():
    scanner = BleakScanner(detection_callback)
    await scanner.start()

    print("Scanning... Walk around slowly. Press Ctrl+C to stop.\n")

    try:
        while True:
            await asyncio.sleep(1)
    except KeyboardInterrupt:
        pass

    await scanner.stop()

asyncio.run(main())
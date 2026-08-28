from bleak import BleakScanner
import asyncio

TARGET_NAME = "Glasses-Tracker"

async def scan():
    print("Scanning for Bluetooth devices...\n")

    devices = await BleakScanner.discover(timeout=5.0)

    found = False

    for d in devices:
        print(f"Name: {d.name}   Address: {d.address}")

        if d.name == TARGET_NAME:
            found = True
            print("\n✅ FOUND YOUR GLASSES!")

    if not found:
        print("\n❌ Glasses-Tracker not found.")

asyncio.run(scan())
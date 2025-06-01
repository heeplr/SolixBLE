#!/usr/bin/env python

"""
monitor SolixBLE device

"""

import asyncio
import json
import logging

from bleak import BleakScanner

import SolixBLE


logging.basicConfig(level=logging.INFO)


async def main():
    # timestamp of current frame
    last_update = None
    # callback to handle state changes
    def update():
        # silently ignore updates without telemetry data
        nonlocal last_update
        if not device.last_update or device.last_update == last_update:
            return

        dataframe = {
            "time": device.last_update.strftime("%Y-%m-%dT%H:%M:%S"),
            "solar_power_in": device.solar_power_in,
            "battery_percent": device.battery_percentage,
            "battery_charge_power": device.battery_charge_power,
            "battery_temp": device.battery_temperature,
            "ac_power_out": device.ac_power_out,
            "unknown1": device.unknown1,
            "unknown2": device.unknown2,
            "unknown3": device.unknown3,
            "unknown4": device.unknown4,
            "unknown5": device.unknown5,
            "unknown6": device.unknown6,
            "unknown7": device.unknown7,
            "unknown8": device.unknown8,
            "unknown9": device.unknown9,
            "unknown10": device.unknown10,
            "unknown11": device.unknown11
        }
        print(json.dumps(dataframe))

        # remember timestamp of this frame
        last_update = device.last_update


    # Find device
    devices = await SolixBLE.discover_devices()

    # no device found?
    if len(devices) <= 0:
        exit(1)

    # Initialize the device
    device = SolixBLE.SolixBLEDevice(devices[0])

    # register callback
    device.add_callback(update)

    # Connect
    connected = await device.connect()
    if not connected:
        # could not connect
        exit(1)

    if not device.available:
        # connected but unable to subscribe to telemetry
        exit(1)

    # run forever
    await asyncio.Future()


if __name__ == "__main__":
    asyncio.run(main())

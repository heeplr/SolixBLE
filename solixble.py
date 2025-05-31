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

    # Find device
    devices = await SolixBLE.discover_devices()

    # Initialize the device
    device = SolixBLE.SolixBLEDevice(devices[0])

    # timestamp of current frame
    last_update = None
    # callback to handle state changes
    def update():
        # silently ignore updates without telemetry data
        nonlocal last_update
        if not device.last_update or device.last_update == last_update:
            return

        dataframe = {
            "time": device.last_update,
            "solar_power_in": device.solar_power_in,
            "battery_percent": device.battery_percentage,
            "battery_charge_power": device.battery_charge_power,
            "battery_temp": device.battery_temperature,
            "ac_power_out": device.ac_power_out
        }
        print(dataframe)

        # remember timestamp of this frame
        last_update = device.last_update


    # register callback
    device.add_callback(update)

    # Connect
    connected = await device.connect()

    if not connected:
        raise Exception

    # Do nothing, the library will print status updates in debug mode
    await asyncio.sleep(300)


if __name__ == "__main__":
    asyncio.run(main())

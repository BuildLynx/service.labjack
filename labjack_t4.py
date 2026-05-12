from labjack import ljm
from lynx_sdk.components.service import Service
from lynx_sdk.utils.mqtt_client import InboundMessage
from typing import Callable

default_kwargs = {
        "interval_microseconds": 1,
        "device_type": "ANY",
        "connection_type": "ANY",
        "identifier": "ANY"}
kwargs = default_kwargs

# =Open device here if needed=
handle:int = ljm.openS(kwargs["device_type"], kwargs["connection_type"], kwargs["identifier"])
ljm.startInterval(handle, kwargs["interval_microseconds"])


service = Service(
    id="labjackT4",
    title="LabJack T4",
    description="Controls a LabJack T4")

@service.new_channel(
    id="AIN0",
    title="Analog Input 0",
    description="Analog input 0 of the LabJack T4",
    output_data_schema={
        "voltage": {
            "type": "number",
            "unit": "V",
            "minimum": -10,
            "maximum": 10
        }
    })
def sample_voltage(request: InboundMessage, continue_sampling: Callable):
    while continue_sampling(default_interval=0.1):
        ljm.waitForNextInterval(handle)
        yield {"voltage": ljm.eReadName(handle, "AIN0")}


if __name__ == "__main__":
    service.start()
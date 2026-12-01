from dataclasses import dataclass

import numpy.lib.stride_tricks

from ..types import Payload

@dataclass
class InitialVelocity:
    initialVelocity: float

    def process(self, payload: Payload) -> None:
        payload.speed_data.speed += self.initialVelocity

@dataclass
class AccelMovingAverage:
    window: int
    def process(self, payload: Payload) -> None:
        # acting on payload.accel_data (Timed1DIMU)
        strideView = numpy.lib.stride_tricks.sliding_window_view(payload.accel_data.accel, self.window)
        print(f"strideView length: {len(strideView)}")
        print(f"accel_data length: {len(payload.accel_data.accel)}")
        # .. there's nine fewer? what's going on here
        payload.accel_data.accel = strideView.mean(axis=-1) # the last axis
        pass
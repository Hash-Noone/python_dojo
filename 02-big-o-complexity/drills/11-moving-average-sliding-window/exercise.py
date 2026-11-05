"""
Drill 11: Moving Average via Sliding Window
Module: 02-big-o-complexity
"""
from collections import deque


class MovingAverage:
    """
    Computes moving average over a sliding window in O(1) time per element.
    """

    def __init__(self, size: int):
        # TODO: Initialize window queue, capacity, and running sum
        self.size = size
        self.window = deque()
        self.running_sum = 0.0

    def next(self, val: int | float) -> float:
        """
        Adds val to stream and returns current moving average in O(1) time.
        """
        # TODO: Update running sum and sliding window
        self.window.append(val)
        self.running_sum += val

        if len(self.window) > self.size:
            self.running_sum -= self.window.popleft()
        return self.running_sum / len(self.window)

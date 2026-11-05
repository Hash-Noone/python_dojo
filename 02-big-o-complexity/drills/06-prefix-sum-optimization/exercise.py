"""
Drill 06: Prefix Sum Optimization
Module: 02-big-o-complexity
"""


class RangeSumQuery:
    """
    Precomputes running prefix sums to answer range queries in O(1) time.
    """

    def __init__(self, nums: list[int]):
        self.prefix = [0]

        for num in nums:
            self.prefix.append(self.prefix[-1] + num)

    def query(self, left: int, right: int) -> int:
        """
        Returns sum of nums[left:right+1] in strictly O(1) time.
        """
        return self.prefix[right+1] -self.prefix[left] 

from typing import List

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        indexByValue={}
        for currentIndex,currentValue in enumerate(nums):
            neededValue=target-currentValue
            if neededValue in indexByValue:
                return [indexByValue[neededValue],currentIndex]
            indexByValue[currentValue]=currentIndex
        return []
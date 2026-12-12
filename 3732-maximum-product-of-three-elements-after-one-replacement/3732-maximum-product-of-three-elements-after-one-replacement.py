
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort(key=abs)

        a = abs(nums[-1])
        b = abs(nums[-2])

        return a * b * 100000

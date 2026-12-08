
class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        total = sum(nums)
        left_sum = 0
        min_diff = float('inf')
        answer = 0

        for i in range(len(nums)):
            left_sum += nums[i]

            left_avg = left_sum // (i + 1)

            right_sum = total - left_sum

            if i == len(nums) - 1:
                right_avg = 0
            else:
                right_avg = right_sum // (len(nums) - i - 1)

            diff = abs(left_avg - right_avg)

            if diff < min_diff:
                min_diff = diff
                answer = i

        return answer

class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:

        left = 0
        total = 0
        min_length = len(nums) + 1

        for right in range(len(nums)):

            total += nums[right]

            while total >= target:

                length = right - left + 1

                if length < min_length:
                    min_length = length

                total -= nums[left]
                left += 1

        if min_length == len(nums) + 1:
            return 0

        return min_length
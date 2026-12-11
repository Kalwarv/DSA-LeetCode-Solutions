class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        total=sum(nums[:k])

        max_total=total

        for i in range(k,len(nums)):

            total=total-nums[i-k] #remove the last value
            total=total+nums[i]   #adding the next value

            max_total=max(max_total,total)

        return max_total/k
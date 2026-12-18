class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        # Create a result list of same length, filled with 1
        result = [1] * len(nums)

        # Store the product of numbers on the left side
        left = 1

        # Traverse the array from left to right
        for i in range(len(nums)):

            # Store the product of all numbers before current index
            result[i] = left

            # Multiply current number to update left product for next index
            left *= nums[i]

        # Store the product of numbers on the right side
        right = 1

        # Traverse the array from right to left
        for i in range(len(nums) - 1, -1, -1):

            # Multiply left product with right product
            # This gives product of all numbers except current number
            result[i] *= right

            # Multiply current number to update right product for next index
            right *= nums[i]

        # Return the final array
        return result
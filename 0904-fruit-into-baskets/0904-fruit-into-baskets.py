class Solution:
    def totalFruit(self, fruits: list[int]) -> int:

        # Starting position of our window
        left = 0

        # Stores fruit types and their counts
        count = {}

        # Stores the maximum fruits collected
        max_fruits = 0

        # right moves forward and adds fruits to our window
        for right in range(len(fruits)):

            # If fruit already exists, increase its count
            if fruits[right] in count:
                count[fruits[right]] += 1

            # Otherwise, add this new fruit type to dictionary
            else:
                count[fruits[right]] = 1

            # We can have maximum 2 different fruit types
            # If we have more than 2, shrink the window
            while len(count) > 2:

                # Remove one fruit from the left side
                count[fruits[left]] -= 1

                # If its count becomes zero, remove that fruit type
                if count[fruits[left]] == 0:
                    del count[fruits[left]]

                # Move left pointer forward
                left += 1

            # Calculate current window length
            length = right - left + 1

            # Update maximum if current window is bigger
            if length > max_fruits:
                max_fruits = length

        # Return the maximum fruits collected
        return max_fruits
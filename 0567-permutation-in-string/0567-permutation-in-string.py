class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        # Window must be same length as s1
        k = len(s1)

        # Check every continuous window of size k
        for left in range(len(s2) - k + 1):

            # Get current substring
            window = s2[left:left + k]

            # If both strings have same characters and counts
            if sorted(window) == sorted(s1):
                return True

        # No permutation found
        return False
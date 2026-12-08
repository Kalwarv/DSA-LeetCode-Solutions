class Solution:
    def minimumSteps(self, s: str) -> int:
        left=0
        step=0

        for right in range(len(s)):
            if s[right]=='1':
                left+=1
            elif s[right]=='0':
                step=step+left
            
        return step
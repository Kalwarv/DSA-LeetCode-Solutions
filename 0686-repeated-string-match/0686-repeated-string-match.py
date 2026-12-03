class Solution:
    def repeatedStringMatch(self, a: str, b: str) -> int:
        result=""
        count=0

        while len(result)<len(b):
            result+=a
            count+=1

        if b in result:
            return count
        
        result+=a
        count+=1

        if b in result:
            return count

        return -1
        

        
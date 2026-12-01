class Solution:
    def compress(self, chars: list[str]) -> int:
        i=0
        k=0

        while i < len(chars):
            current_char = chars[i]
            count=0

            while i < len(chars) and chars[i]==current_char:
                i+=1
                count+=1

            chars[k]=current_char 
            k+=1

            if count > 1:
                for digit in str(count):
                    chars[k] = digit
                    k+=1
                
        return k
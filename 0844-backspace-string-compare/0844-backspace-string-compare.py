class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        stack1=[]
        stack2=[]
        for i in range(len(s)):
            if s[i]!='#':
                stack1.append(s[i])
            elif s[i]=='#':
                if stack1: #if suppose stack is ### and we apply pop then it would raise Indexerror so thats why we check if it contains something.
                    stack1.pop()
                
        for j in range(len(t)):        
            if t[j]!='#':
                stack2.append(t[j])
            elif t[j]=='#':
                if stack2:
                    stack2.pop()
        
        if stack1==stack2:
            return True
        else:
            return False
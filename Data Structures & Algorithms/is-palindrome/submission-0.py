class Solution:
    def isPalindrome(self, s: str) -> bool:
        count=0
        cleaned=""
        for char in s:
            if (char.isalnum()):
                cleaned+=char
        cleaned=cleaned.lower()      
        for i in range(len(cleaned)):
            if cleaned[i]==cleaned[len(cleaned)-i-1]:
                count+=1
        if count==len(cleaned):
            return True  
        else:
            return False          
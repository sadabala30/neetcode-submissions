class Solution:
    def isPalindrome(self, s: str) -> bool:
       
        cs = "".join(char.lower() for char in s if char.isalnum())
        n = len(cs)
        l,r=0,n-1
        while l<r:
            if cs[l] != cs[r]:
                return False
            l+=1
            r-=1
        return True
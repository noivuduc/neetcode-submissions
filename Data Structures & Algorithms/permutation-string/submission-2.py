class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        l = 0

        for r in range(len(s2)):
            if r - l + 1 < len(s1):
                continue

            sub = s2[l:r + 1]
            if self.isPermutation(sub, s1):
                return True
            
            l += 1
        
        return False

    def isPermutation(self, s1, s2):
        ch = [0] * 26

        for i in range(len(s1)):
            ch[ord(s1[i]) - ord('a')] += 1
            ch[ord(s2[i]) - ord('a')] -= 1
        
        return all(v == 0 for v in ch)
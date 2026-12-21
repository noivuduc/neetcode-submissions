class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counter = [0] * 26
        ans = 0
        left = 0
        for right in range(len(s)):
            counter[ord(s[right]) - ord('A')] += 1
            if right - left + 1 - max(counter) <= k:
                ans = max(ans, right - left + 1)
            else:
                while right - left + 1 - max(counter) > k:
                    counter[ord(s[left]) - ord('A')] -= 1
                    left += 1
        
        return ans

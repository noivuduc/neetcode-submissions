class Solution:
    def minWindow(self, s: str, t: str) -> str:
        count_t = Counter(t)
        cur_window = defaultdict(int)
        need = len(count_t)
        have = 0
        left = 0
        min_substring = math.inf
        ans = []
        for right in range(len(s)):
            c = s[right]
            cur_window[c] += 1
            if cur_window[c] == count_t[c]:
                have += 1
            while have == need:
                if min_substring > right - left + 1:
                    ans = [left, right]
                    min_substring = right - left + 1

                cur_window[s[left]] -= 1
                if s[left] in count_t and cur_window[s[left]] < count_t[s[left]]:
                    have -= 1
                left += 1

        return "" if not ans else s[ans[0]:ans[1]+1]
        # X = 1
        # Y = 1
        # Z = 1
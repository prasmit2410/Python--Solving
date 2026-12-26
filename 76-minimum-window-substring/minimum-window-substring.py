from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t or len(t) > len(s):
            return ""

        need = Counter(t)
        required = len(need)  # number of unique characters in t still needing full count

        window = {}
        formed = 0  # number of unique characters meeting their required count in window

        best_len = float("inf")
        best_range = (0, 0)

        left = 0
        for right, ch in enumerate(s):
            window[ch] = window.get(ch, 0) + 1
            if ch in need and window[ch] == need[ch]:
                formed += 1

            # Try shrinking the window while it remains valid
            while left <= right and formed == required:
                current_len = right - left + 1
                if current_len < best_len:
                    best_len = current_len
                    best_range = (left, right)

                drop = s[left]
                window[drop] -= 1
                if drop in need and window[drop] < need[drop]:
                    formed -= 1
                left += 1

        return "" if best_len == float("inf") else s[best_range[0]:best_range[1] + 1]

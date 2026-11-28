class Solution:
    def shortestBeautifulSubstring(self, s: str, k: int) -> str:
        left = 0
        ones = 0
        best = ""

        for right in range(len(s)):
            ones += int(s[right])

            while ones == k and s[left] == '0':
                left += 1

            if ones == k:
                window = s[left:right + 1]
                if not best or len(window) < len(best) or \
                   (len(window) == len(best) and window < best):
                    best = window
                left += 1 
                ones -= 1

        return best

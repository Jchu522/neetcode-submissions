class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        l = 0
        r = 0
        seen = set()
        best = 0 
        while r < len(s):

            while s[r] in seen:
                if s[l] in seen:
                    seen.remove(s[l]) 
                l += 1
                
            seen.add(s[r])
            r += 1
            best = max(best, len(seen))


        return best



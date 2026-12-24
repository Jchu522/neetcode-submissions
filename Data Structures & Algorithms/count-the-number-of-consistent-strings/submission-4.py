class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        allow = set(allowed)
        res = 0 
        for w in words:
            bol = False
            for c in w:
                if c not in allowed:
                    bol = True
                    break
            if bol == False:
                res += 1
            
        return res
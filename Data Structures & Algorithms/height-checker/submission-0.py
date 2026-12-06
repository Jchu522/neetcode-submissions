class Solution:
    def heightChecker(self, heights: List[int]) -> int:
        #standing in non decresing order
        # expected where i iss the expected height
        # heights - current order of 0 indexed 

        # i can sort and then check the amount of discrepencies 
        # O(nlog(n))
        res = 0
        expected = sorted(heights)
        for i, ind in enumerate(heights):
            if expected[i] != ind:
                res += 1
        return res





        # min so far 
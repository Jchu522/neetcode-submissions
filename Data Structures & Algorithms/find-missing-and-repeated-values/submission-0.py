class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:

        
        missing = set([i for i in range(1, len(grid) ** 2 + 1)]) 
        #make a set with all of the numbers remove as we go
        #checking which one we have seen so far is easy if we havent removed yet
        ret = []

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] not in missing:
                    ret.append(grid[r][c])
                else:
                    missing.remove(grid[r][c])
        
        ret.append(list(missing)[0])
        return ret

class Solution:
    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:
        
        def findPeak(arr):

            l = 0
            r = arr.length() - 1
            while r >= l:
                
                m = (r + l )// 2
                if arr.get(m-1) < arr.get(m) > arr.get(m+1):
                    return m
                elif arr.get(m-1) < arr.get(m) < arr.get(m+1):
                    l = m + 1
                else:
                    r = m - 1
            return l

        peak = findPeak(mountainArr)
        print(mountainArr.get(peak))
        if mountainArr.get(peak) == target:
            return peak
        l = 0 
        r = peak
        while r >= l:
                
                m = (r + l )// 2
                val = mountainArr.get(m)
                if val == target:
                    return m
                elif val > target:
                    r = m -1
                else:
                    l = m + 1
        
        l = peak
        r = mountainArr.length() - 1
        
        while r >= l:
                
                m = (r + l )// 2
                val = mountainArr.get(m)
                if val == target:
                    return m
                elif val < target:
                    r = m -1
                else:
                    l = m + 1
        
        return -1

class Solution:
    def findLucky(self, arr: List[int]) -> int:
        largest = -1 

        # I can make a hashmap and check through each value: count
        # i can change largest depending on max(largest, value)

        count = {}

        for n in arr:
            count[n] = 1 + count.get(n, 0)
        
        for val, counter in count.items():
            if val == counter:
                largest = max(largest, val)

        return largest
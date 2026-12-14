class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        ret = []
        index = {}

        for ind, num in enumerate(nums2):
            index[num] = ind

        for i, n in enumerate(nums1):
            ind = index[n]

            # now i have the index i need to check everything 
            # after ind until i find something greater or i pass the end 
            # of the list
            for j in range(ind, len(nums2)):
                if j == len(nums2) - 1:
                    if nums2[j] > nums2[ind]:
                        ret.append(nums2[j])
                    else:
                        ret.append(-1)
                else:
                    if nums2[j] > nums2[ind]:
                            ret.append(nums2[j])
                            break

        return ret
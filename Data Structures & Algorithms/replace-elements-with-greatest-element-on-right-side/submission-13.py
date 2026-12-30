class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        n = len(arr)
        rmax = -1
        nums = [0]*n
        for i in range(n-1,-1,-1):
            nums[i] = rmax
            rmax = max(rmax,arr[i])
        return nums



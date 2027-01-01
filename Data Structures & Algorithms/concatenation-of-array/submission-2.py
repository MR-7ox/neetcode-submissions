class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        n = len(nums)
        arr = [0]*2*n
        for i in range(2*n):
            no = nums[i%n]
            arr[i] = no 
        return arr


        
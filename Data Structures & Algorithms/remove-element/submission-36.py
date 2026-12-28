class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        
        res = []
        c = 0
        for i in nums:
            if i != val:
                c += 1
                res.append(i)
        for i in  range(c):
            nums[i] = res[i]
        
                

        return c


class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        result=[]
        count =0
        for num in nums:
            count+=num
            result.append(count)
        return result
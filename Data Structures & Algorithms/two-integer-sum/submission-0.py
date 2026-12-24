class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        res={}
        out=[]
        for i in range(len(nums)):
            if nums[i] in res:
                out.append(i)
                out.append(res.get(nums[i]))
                out.sort()
                return out
            else:
                no=target-nums[i]
                res[no]=i

        return 

    
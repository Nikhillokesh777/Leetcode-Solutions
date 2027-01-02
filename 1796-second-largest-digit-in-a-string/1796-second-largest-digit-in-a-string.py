class Solution:
    def secondHighest(self, s: str) -> int:
        nums = []
        for i in s:
            if i.isdigit():
                nums.append(int(i))
        nums = list(set(nums))
        nums.sort(reverse=True)
        if len(nums) < 2:
            return -1
        return nums[1]
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        yes = set()
        for n in nums:
            if n in yes:
                return True
            yes.add(n)
        return False


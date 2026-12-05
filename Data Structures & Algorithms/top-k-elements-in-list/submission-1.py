class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        mapp = {}
        for i in nums:
            mapp[i] = mapp.get(i,0)+1
        mapp = dict(sorted(mapp.items(),key = lambda item:item[1],reverse=True))
        return list(mapp)[0:k]
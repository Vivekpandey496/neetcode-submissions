class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        mapp = {}
        for i in nums:
            mapp[i] = mapp.get(i,0)+1
        arr = []
        for p,v in mapp.items():
            arr.append([v,p])
        arr.sort()

        res = []
        while len(res)<k:
            res.append(arr.pop()[1])
        return res
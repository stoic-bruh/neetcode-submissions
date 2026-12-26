class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        path = []
        candidates.sort()

        def dfs(start):
            if sum(path) == target:
                res.append(path.copy())
                return

            if sum(path) > target:
                return

            for i in range(start, len(candidates)):
                if i > start and candidates[i] == candidates[i-1]:
                    continue

                path.append(candidates[i])
                dfs(i + 1)
                path.pop()

        dfs(0)
        return res
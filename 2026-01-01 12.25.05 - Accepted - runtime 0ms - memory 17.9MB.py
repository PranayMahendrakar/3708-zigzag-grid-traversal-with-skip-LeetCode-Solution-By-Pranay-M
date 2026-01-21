class Solution:
    def zigzagTraversal(self, grid: List[List[int]]) -> List[int]:
        result = []
        skip = False
        for i, row in enumerate(grid):
            if i % 2 == 1:
                row = row[::-1]
            for val in row:
                if not skip:
                    result.append(val)
                skip = not skip
        return result
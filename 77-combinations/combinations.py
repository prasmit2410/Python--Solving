class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        result = []
        path = []

        def backtrack(start: int) -> None:
            if len(path) == k:
                result.append(path[:])
                return

            # Need (k - len(path)) more numbers; stop early if fewer remain
            needed = k - len(path)
            max_start = n - needed + 1

            for num in range(start, max_start + 1):
                path.append(num)
                backtrack(num + 1)
                path.pop()

        backtrack(1)
        return result

        
class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:

        parent = list(range(len(s)))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            px = find(x)
            py = find(y)

            if px != py:
                parent[px] = py

        # Step 1: Connect the indices
        for a, b in pairs:
            union(a, b)

        # Step 2: Group indices and characters
        groups = {}

        for i in range(len(s)):
            root = find(i)

            if root not in groups:
                groups[root] = []

            groups[root].append(i)

        # Step 3: Rearrange characters in each group
        result = list(s)

        for indices in groups.values():
            chars = sorted(s[i] for i in indices)

            for i, char in zip(sorted(indices), chars):
                result[i] = char

        return ''.join(result)
        
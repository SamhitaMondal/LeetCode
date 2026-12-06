class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:

        from collections import defaultdict

        adj = defaultdict(list)
        indegree = defaultdict(int)
        outdegree = defaultdict(int)

        # Step 1: Build the graph
        for u, v in pairs:
            adj[u].append(v)
            outdegree[u] += 1
            indegree[v] += 1

        # Step 2: Find the starting node
        start = pairs[0][0]

        for node in outdegree:
            if outdegree[node] - indegree[node] == 1:
                start = node
                break

        # Step 3: Hierholzer's Algorithm
        stack = [start]
        path = []

        while stack:
            node = stack[-1]

            if adj[node]:
                next_node = adj[node].pop()
                stack.append(next_node)
            else:
                path.append(stack.pop())

        # Step 4: Reverse the path
        path.reverse()

        # Step 5: Convert nodes into pairs
        result = []

        for i in range(len(path) - 1):
            result.append([path[i], path[i + 1]])

        return result
        
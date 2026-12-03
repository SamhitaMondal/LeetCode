from collections import defaultdict, deque

class Solution:
    def sortItems(self, n, m, group, beforeItems):

        # Step 1: Assign separate groups to ungrouped items
        for i in range(n):
            if group[i] == -1:
                group[i] = m + i

        totalGroups = m + n

        # Step 2: Create two graphs
        itemGraph = defaultdict(list)
        groupGraph = defaultdict(list)

        itemIndegree = [0] * n
        groupIndegree = [0] * totalGroups

        # Step 3: Build the graphs
        for i in range(n):
            for prev in beforeItems[i]:

                # Item-level dependency
                itemGraph[prev].append(i)
                itemIndegree[i] += 1

                # Group-level dependency
                if group[prev] != group[i]:
                    groupGraph[group[prev]].append(group[i])
                    groupIndegree[group[i]] += 1

        # Step 4: Topological sorting function
        def topoSort(graph, indegree, size):

            q = deque()

            for i in range(size):
                if indegree[i] == 0:
                    q.append(i)

            result = []

            while q:
                node = q.popleft()
                result.append(node)

                for neighbor in graph[node]:
                    indegree[neighbor] -= 1

                    if indegree[neighbor] == 0:
                        q.append(neighbor)

            if len(result) == size:
                return result

            return []

        # Step 5: Sort items
        sortedItems = topoSort(itemGraph, itemIndegree, n)

        if not sortedItems:
            return []

        # Step 6: Sort groups
        sortedGroups = topoSort(
            groupGraph, groupIndegree, totalGroups
        )

        if not sortedGroups:
            return []

        # Step 7: Put items into their respective groups
        groupItems = defaultdict(list)

        for item in sortedItems:
            groupItems[group[item]].append(item)

        # Step 8: Combine groups in sorted order
        answer = []

        for g in sortedGroups:
            answer.extend(groupItems[g])

        return answer
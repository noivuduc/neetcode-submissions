class Solution:
    def topologicalSort(self, n: int, edges: List[List[int]]) -> List[int]:
        graph = defaultdict(list)

        indegree = [0] * n

        for u, v in edges:
            graph[u].append(v)
            indegree[v] += 1
        
        q = deque([])
        for i in range(len(indegree)):
            if indegree[i] == 0:
                q.append(i)
        ans = []
        while q:
            node = q.popleft()
            ans.append(node)
            for adj in graph[node]:
                indegree[adj] -= 1
                if indegree[adj] == 0:
                    q.append(adj)
        
        return [] if sum(indegree) > 0 else ans


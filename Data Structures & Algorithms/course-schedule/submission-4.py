class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = {}
        for i in range(numCourses):
            adj[i] = []
        indegree = [0] * numCourses
        for a, b in prerequisites:
            adj[b].append(a)
            indegree[a] += 1

        seen = set()

        q = deque()
        for r in range(numCourses):
            if indegree[r] == 0:
                q.append(r)

        while q:
            node = q.popleft()
            seen.add(node)
            for nbr in adj[node]:
                indegree[nbr] -= 1
                if indegree[nbr] == 0:
                    q.append(nbr)
                    
        return len(seen) == numCourses

        
        
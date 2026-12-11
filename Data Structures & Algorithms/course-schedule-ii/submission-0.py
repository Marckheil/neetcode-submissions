class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj = {}
        for r in range(numCourses):
            adj[r] = []
        indegree = [0] * numCourses
        for a, b in prerequisites:
            adj[b].append(a)
            indegree[a] += 1
        if not prerequisites:
            return list(numCourses)
        stack = []
        for r in range(numCourses):
            if indegree[r] == 0:
                stack.append(r)
            
        order = [] 
        while stack:
            node = stack.pop()
            order.append(node)
            for nbr in adj[node]:
                indegree[nbr] -= 1
                if indegree[nbr] == 0:
                    stack.append(nbr)
        return order if len(order) == numCourses else []
                    
        

        
        
        
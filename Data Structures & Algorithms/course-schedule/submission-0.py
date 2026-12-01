class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        preMap = {i : [] for i in range(numCourses)}
        for crs, pre in prerequisites:
            preMap[crs].append(pre)
        
        visit = set()
        def dfs(crs):
            if crs in visit:
                return False
            
            if preMap[crs] == []:
                return True
            
            visit.add(crs)
            for pre in preMap[crs]:
                if not dfs(pre):
                    return False
            
            visit.remove(crs)
            preMap[crs] = []
            return True
        
        for csr in range(numCourses):
            if not dfs(csr):
                return False
        
        return True

        # TC = O(V + E)
        # SC = O(V) excluding the cloned graph
        # V = number of vertices (nodes)
        # E = number of edges
    
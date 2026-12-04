class Solution:
    def destCity(self, paths: List[List[str]]) -> str:
        dep=set()
        for path in paths :
            dep.add(path[0])
        for path in paths :
            if path[1] not in dep:
                return path[1]

            

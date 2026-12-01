class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        unvisited = list(range(n))
        visited = []

        dist = {node: float('inf') for node in range(n)}
        prev = {node: None for node in range(n)}
        dist[src] = 0

        adj = defaultdict(list)
        for node, neighbor, weight in edges:
            adj[node].append((neighbor,weight))
           
        while unvisited:
            currNode = min(unvisited,key=lambda node: dist[node])
            if dist[currNode] == float('inf'):
                break
            unvisited.remove(currNode)
            visited.append(currNode)
            for neighbor,weight in adj[currNode]:
                if neighbor in unvisited and dist[currNode] + weight < dist[neighbor]:
                    dist[neighbor] = dist[currNode] + weight
                    prev[neighbor] = currNode
        return {node: (d if d != float('inf') else -1) for node, d in dist.items()}

            
class Graph:
    def __init__(self,vertices):
        self.V = vertices

        self.matrix = [[0 for _ in range(vertices)]
                        for _ in range(vertices)]
        
    def display(self):
        for row in self.matrix:
            print(row)

    def add_edge(self,u,v):
        self.matrix[u][v]=1
        self.matrix[v][u]=1

    def remove_edge(self,u,v):
        self.matrix[u][v]=0
        self.matrix[v][u]=0
        

G=Graph(4)

print("Adjency Matrix")

G.add_edge(0,1)
G.add_edge(0,2)
G.add_edge(1,3)
G.add_edge(2,3)
G.remove_edge(1,3)
G.display()


import heapq

graph = {
    "A": {"B": 2, "C": 4},
    "B": {"A": 2, "D": 7, "C": 1},
    "C": {"A": 4, "B": 1, "E": 3},
    "D": {"B": 7, "F": 2},
    "E": {"C": 3, "F": 5, "G": 6},
    "F": {"D": 2, "E": 5},
    "G": {"E": 6}
}

def best_route(start, end):
    queue = [(0, start, [])]
    visited = set()
    
    while queue:
        cost, node, path = heapq.heappop(queue)
        if node in visited:
            continue
        path = path + [node]
        if node == end:
            return path, cost
        visited.add(node)
        for neighbor, weight in graph[node].items():
            heapq.heappush(queue, (cost + weight, neighbor, path))
    return None, None

def main():
    print("======================================")
    print("  SISTEMA INTELIGENTE DE RUTAS")
    print("  Autor: David Alejandro Spencer")
    print("  Universidad Iberoamericana")
    print("======================================\n")

    print("Estaciones disponibles:")
    print(", ".join(graph.keys()))
    print()

    start = input("Ingrese estación de inicio: ").strip().upper()
    if start not in graph:
        print("Error: estación no válida.")
        return

    end = input("Ingrese estación de destino: ").strip().upper()
    if end not in graph:
        print("Error: estación no válida.")
        return

    path, total = best_route(start, end)

    if path:
        print("\nMejor ruta encontrada:")
        print(" → ".join(path))
        print("Costo total:", total)
    else:
        print("No se encontró una ruta válida.")

if __name__ == "__main__":
    main()


import networkx as nx
from collections import deque
from ex1 import create_kyiv_metro_graph


def dfs_recursive(graph, start, goal, path=None, visited=None):
    if path is None:
        path = []
    if visited is None:
        visited = set()
    
    path = path + [start]
    visited.add(start)
    
    if start == goal:
        return path
    
    for neighbor in graph.neighbors(start):
        if neighbor not in visited:
            result = dfs_recursive(graph, neighbor, goal, path, visited)
            if result is not None:
                return result
    
    return None


def dfs_iterative(graph, start, goal):
    visited = set()
    stack = [(start, [start])]
    
    while stack:
        vertex, path = stack.pop()
        
        if vertex == goal:
            return path
        
        if vertex not in visited:
            visited.add(vertex)
            
            for neighbor in reversed(list(graph.neighbors(vertex))):
                if neighbor not in visited:
                    stack.append((neighbor, path + [neighbor]))
    
    return None


def bfs_iterative(graph, start, goal):
    visited = set()
    queue = deque([(start, [start])])
    
    while queue:
        vertex, path = queue.popleft()
        
        if vertex == goal:
            return path
        
        if vertex not in visited:
            visited.add(vertex)
            
            for neighbor in graph.neighbors(vertex):
                if neighbor not in visited:
                    queue.append((neighbor, path + [neighbor]))
    
    return None


def dfs_all_paths(graph, start):
    visited = set()
    order = []
    stack = [start]
    
    while stack:
        vertex = stack.pop()
        if vertex not in visited:
            visited.add(vertex)
            order.append(vertex)
            for neighbor in reversed(list(graph.neighbors(vertex))):
                if neighbor not in visited:
                    stack.append(neighbor)
    
    return order


def bfs_all_paths(graph, start):
    visited = set()
    order = []
    queue = deque([start])
    
    while queue:
        vertex = queue.popleft()
        if vertex not in visited:
            visited.add(vertex)
            order.append(vertex)
            for neighbor in graph.neighbors(vertex):
                if neighbor not in visited:
                    queue.append(neighbor)
    
    return order


def compare_algorithms(G, start, goal):
    print(f"ПОРІВНЯННЯ АЛГОРИТМІВ DFS ТА BFS")
    print(f"Маршрут: {start} → {goal}")
    
    # DFS
    dfs_path = dfs_iterative(G, start, goal)
    print(f"\nDFS (пошук у глибину):")
    if dfs_path:
        print(f"   Шлях: {' → '.join(dfs_path)}")
        print(f"   Довжина шляху: {len(dfs_path) - 1} станцій")
    else:
        print("   Шлях не знайдено")
    
    # BFS
    bfs_path = bfs_iterative(G, start, goal)
    print(f"\nBFS (пошук у ширину):")
    if bfs_path:
        print(f"   Шлях: {' → '.join(bfs_path)}")
        print(f"   Довжина шляху: {len(bfs_path) - 1} станцій")
    else:
        print("   Шлях не знайдено")
    
    # Порівняння з networkX
    print(f"\nПорівняння з networkX:")
    nx_dfs_path = list(nx.dfs_edges(G, source=start))
    nx_bfs_path = list(nx.bfs_edges(G, source=start))
    
    # Найкоротший шлях за networkX
    nx_shortest = nx.shortest_path(G, start, goal)
    print(f"   Найкоротший шлях (networkX): {' → '.join(nx_shortest)}")
    print(f"   Довжина: {len(nx_shortest) - 1} станцій")
    
    return dfs_path, bfs_path


def analyze_traversal(G, start_station):
    print(f"АНАЛІЗ ПОВНОГО ОБХОДУ ГРАФА")
    print(f"Початкова станція: {start_station}")
    
    # DFS
    dfs_order = dfs_all_paths(G, start_station)
    print(f"\nDFS - порядок відвідування ({len(dfs_order)} станцій):")
    print(f"   {' → '.join(dfs_order[:10])}...")
    print(f"   ...{' → '.join(dfs_order[-5:])}")
    
    # BFS
    bfs_order = bfs_all_paths(G, start_station)
    print(f"\nBFS - порядок відвідування ({len(bfs_order)} станцій):")
    print(f"   {' → '.join(bfs_order[:10])}...")
    print(f"   ...{' → '.join(bfs_order[-5:])}")
    
    return dfs_order, bfs_order

def main():
    # Створюємо граф
    G, red_line, blue_line, green_line = create_kyiv_metro_graph()
    
    # Тестові маршрути
    test_routes = [
        ("Академмістечко", "Вирлиця"),      # Між різними лініями
        ("Героїв Дніпра", "Печерська"),     # Синя → Зелена
        ("Житомирська", "Дарниця"),         # Вздовж червоної лінії
        ("Сирець", "Либідська"),            # Зелена → Синя
    ]
    
    for start, goal in test_routes:
        compare_algorithms(G, start, goal)
        print("\n")
    
    # Аналіз повного обходу
    analyze_traversal(G, "Хрещатик")  # Центральна станція


if __name__ == "__main__":
    main()

import networkx as nx
from ex1 import create_kyiv_metro_graph
import heapq


def create_weighted_metro_graph():
    G = nx.Graph()
    
    # Червона лінія з вагами (час у хвилинах)
    red_line_edges = [
        ("Академмістечко", "Житомирська", 3),
        ("Житомирська", "Святошин", 2),
        ("Святошин", "Нивки", 3),
        ("Нивки", "Берестейська", 2),
        ("Берестейська", "Шулявська", 2),
        ("Шулявська", "Політехнічний інститут", 3),
        ("Політехнічний інститут", "Вокзальна", 2),
        ("Вокзальна", "Університет", 3),
        ("Університет", "Театральна", 2),
        ("Театральна", "Хрещатик", 2),
        ("Хрещатик", "Арсенальна", 3),
        ("Арсенальна", "Дніпро", 4),
        ("Дніпро", "Гідропарк", 3),
        ("Гідропарк", "Лівобережна", 3),
        ("Лівобережна", "Дарниця", 3),
    ]
    
    # Синя лінія з вагами
    blue_line_edges = [
        ("Героїв Дніпра", "Мінська", 3),
        ("Мінська", "Оболонь", 2),
        ("Оболонь", "Почайна", 3),
        ("Почайна", "Тараса Шевченка", 3),
        ("Тараса Шевченка", "Контрактова площа", 2),
        ("Контрактова площа", "Поштова площа", 3),
        ("Поштова площа", "Майдан Незалежності", 2),
        ("Майдан Незалежності", "Площа Льва Толстого", 2),
        ("Площа Льва Толстого", "Олімпійська", 2),
        ("Олімпійська", "Палац Україна", 2),
        ("Палац Україна", "Либідська", 3),
        ("Либідська", "Деміївська", 2),
        ("Деміївська", "Голосіївська", 3),
        ("Голосіївська", "Іподром", 3),
    ]
    
    # Зелена лінія з вагами
    green_line_edges = [
        ("Сирець", "Дорогожичі", 3),
        ("Дорогожичі", "Лук'янівська", 2),
        ("Лук'янівська", "Золоті ворота", 3),
        ("Золоті ворота", "Палац спорту", 2),
        ("Палац спорту", "Кловська", 2),
        ("Кловська", "Печерська", 2),
        ("Печерська", "Дружби народів", 3),
        ("Дружби народів", "Видубичі", 3),
        ("Видубичі", "Славутич", 4),
        ("Славутич", "Осокорки", 3),
        ("Осокорки", "Позняки", 2),
        ("Позняки", "Харківська", 2),
        ("Харківська", "Вирлиця", 3),
    ]
    
    # Пересадочні вузли (час на пересадку)
    transfer_edges = [
        ("Хрещатик", "Майдан Незалежності", 5),
        ("Театральна", "Золоті ворота", 5),
        ("Площа Льва Толстого", "Палац спорту", 5),
    ]
    
    for start, end, weight in red_line_edges:
        G.add_edge(start, end, weight=weight, line="red")
    
    for start, end, weight in blue_line_edges:
        G.add_edge(start, end, weight=weight, line="blue")
    
    for start, end, weight in green_line_edges:
        G.add_edge(start, end, weight=weight, line="green")
    
    for start, end, weight in transfer_edges:
        G.add_edge(start, end, weight=weight, line="transfer")
    
    return G


def dijkstra(graph, start):
    distances = {vertex: float('infinity') for vertex in graph.nodes()}
    distances[start] = 0
    previous = {vertex: None for vertex in graph.nodes()}
    priority_queue = [(0, start)]
    visited = set()
    
    while priority_queue:
        current_distance, current_vertex = heapq.heappop(priority_queue)
        
        if current_vertex in visited:
            continue
        
        visited.add(current_vertex)
        
        if current_distance > distances[current_vertex]:
            continue
        
        for neighbor in graph.neighbors(current_vertex):
            weight = graph[current_vertex][neighbor].get('weight', 1)
            distance = current_distance + weight
            
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = current_vertex
                heapq.heappush(priority_queue, (distance, neighbor))
    
    paths = {}
    for vertex in graph.nodes():
        path = []
        current = vertex
        while current is not None:
            path.append(current)
            current = previous[current]
        path.reverse()
        if path[0] == start:
            paths[vertex] = path
        else:
            paths[vertex] = []
    
    return distances, paths


def dijkstra_between(graph, start, end):
    distances, paths = dijkstra(graph, start)
    return distances[end], paths[end]


def find_all_shortest_paths(G):
    all_paths = {}
    all_distances = {}
    
    for source in G.nodes():
        distances, paths = dijkstra(G, source)
        all_distances[source] = distances
        all_paths[source] = paths
    
    return all_distances, all_paths


def print_shortest_path(G, start, end):
    distance, path = dijkstra_between(G, start, end)
    
    print(f"\nМаршрут: {start} → {end}")
    print(f"   Шлях: {' → '.join(path)}")
    print(f"   Час поїздки: {distance} хвилин")
    print(f"   Кількість станцій: {len(path) - 1}")
    
    # Деталізація маршруту
    print(f"   Деталі маршруту:")
    total_time = 0
    for i in range(len(path) - 1):
        edge_data = G[path[i]][path[i + 1]]
        time = edge_data['weight']
        line = edge_data.get('line', 'unknown')
        total_time += time
        
        action = "Пересадка" if line == 'transfer' else "Поїздка"
        print(f"      {path[i]} → {path[i + 1]}: {time} хв ({action})")
    
    return distance, path


def compare_with_networkx(G, start, end):
    my_distance, my_path = dijkstra_between(G, start, end)
    nx_path = nx.dijkstra_path(G, start, end, weight='weight')
    nx_distance = nx.dijkstra_path_length(G, start, end, weight='weight')
    
    print(f"\nПорівняння з networkX для маршруту {start} → {end}:")
    print(f"   Власна реалізація: {my_distance} хв, шлях довжиною {len(my_path)} станцій")
    print(f"   NetworkX: {nx_distance} хв, шлях довжиною {len(nx_path)} станцій")
    print(f"   Результати {'збігаються' if my_distance == nx_distance else 'НЕ збігаються'}")


def print_distance_table(G, stations):
    print("ТАБЛИЦЯ НАЙКОРОТШИХ ШЛЯХІВ (час у хвилинах)")
    
    header = "{:20}".format("")
    for station in stations:
        short_name = station[:10] + ".." if len(station) > 12 else station
        header += "{:>14}".format(short_name)
    print(header)
    
    # Рядки таблиці
    all_distances, _ = find_all_shortest_paths(G)
    
    for source in stations:
        short_source = source[:18] + ".." if len(source) > 18 else source
        row = "{:20}".format(short_source)
        for target in stations:
            if source == target:
                row += "{:>14}".format("-")
            else:
                dist = all_distances[source][target]
                row += "{:>14}".format(str(int(dist)) if dist != float('infinity') else "∞")
        print(row)


def main():
    G = create_weighted_metro_graph()
    
    print("АЛГОРИТМ ДЕЙКСТРИ ДЛЯ ТРАНСПОРТНОЇ МЕРЕЖІ МЕТРО КИЄВА")
    
    print(f"\nІнформація про граф:")
    print(f" Кількість станцій: {G.number_of_nodes()}")
    print(f" Кількість з'єднань: {G.number_of_edges()}")
    
    total_weight = sum(data['weight'] for u, v, data in G.edges(data=True))
    print(f" Загальний час всіх з'єднань: {total_weight} хвилин")
    
    print("НАЙКОРОТШІ ШЛЯХИ МІЖ СТАНЦІЯМИ")
    
    test_routes = [
        ("Академмістечко", "Вирлиця"),
        ("Героїв Дніпра", "Печерська"),
        ("Житомирська", "Дарниця"),
        ("Сирець", "Либідська"),
        ("Оболонь", "Осокорки"),
    ]
    
    for start, end in test_routes:
        print_shortest_path(G, start, end)
    
    print("ПОРІВНЯННЯ З NETWORKX")
    
    for start, end in test_routes[:3]:
        compare_with_networkx(G, start, end)
    
    key_stations = [
        "Академмістечко",
        "Хрещатик", 
        "Героїв Дніпра",
        "Сирець",
        "Вирлиця",
        "Дарниця"
    ]
    print_distance_table(G, key_stations)
    
    print("АНАЛІЗ НАЙДОВШИХ МАРШРУТІВ")
    
    all_distances, all_paths = find_all_shortest_paths(G)
    
    max_distance = 0
    max_route = (None, None)
    
    for source in all_distances:
        for target, dist in all_distances[source].items():
            if dist != float('infinity') and dist > max_distance:
                max_distance = dist
                max_route = (source, target)
    
    print(f"\nНайдовший найкоротший маршрут:")
    print(f" {max_route[0]} → {max_route[1]}")
    print(f" Час: {max_distance} хвилин")
    print(f" Шлях: {' → '.join(all_paths[max_route[0]][max_route[1]])}")


if __name__ == "__main__":
    main()

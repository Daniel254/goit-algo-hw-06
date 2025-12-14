import networkx as nx
import matplotlib.pyplot as plt


def create_kyiv_metro_graph():
    G = nx.Graph()
    
    red_line = ["Академмістечко", "Житомирська", "Святошин", "Нивки", 
                "Берестейська", "Шулявська", "Політехнічний інститут", 
                "Вокзальна", "Університет", "Театральна", "Хрещатик", 
                "Арсенальна", "Дніпро", "Гідропарк", "Лівобережна", "Дарниця"]
    
    blue_line = ["Героїв Дніпра", "Мінська", "Оболонь", "Почайна", 
                 "Тараса Шевченка", "Контрактова площа", "Поштова площа", 
                 "Майдан Незалежності", "Площа Льва Толстого", "Олімпійська", 
                 "Палац Україна", "Либідська", "Деміївська", "Голосіївська", "Іподром"]
    
    green_line = ["Сирець", "Дорогожичі", "Лук'янівська", "Золоті ворота", 
                  "Палац спорту", "Кловська", "Печерська", "Дружби народів", 
                  "Видубичі", "Славутич", "Осокорки", "Позняки", "Харківська", "Вирлиця"]
    
    all_stations = set(red_line + blue_line + green_line)
    G.add_nodes_from(all_stations)
    
    for i in range(len(red_line) - 1):
        G.add_edge(red_line[i], red_line[i + 1], line="red")
    
    for i in range(len(blue_line) - 1):
        G.add_edge(blue_line[i], blue_line[i + 1], line="blue")
    
    for i in range(len(green_line) - 1):
        G.add_edge(green_line[i], green_line[i + 1], line="green")
    
    G.add_edge("Хрещатик", "Майдан Незалежності", line="transfer")
    G.add_edge("Театральна", "Золоті ворота", line="transfer")
    G.add_edge("Площа Льва Толстого", "Палац спорту", line="transfer")
    
    return G, red_line, blue_line, green_line


def analyze_graph(G):
    print(f"\n Основні характеристики:")
    print(f"   Кількість станцій (вершин): {G.number_of_nodes()}")
    print(f"   Кількість з'єднань (ребер): {G.number_of_edges()}")
    
    degrees = dict(G.degree())
    print(f"\n Статистика ступенів вершин:")
    print(f"   Середній ступінь: {sum(degrees.values()) / len(degrees):.2f}")
    print(f"   Мінімальний ступінь: {min(degrees.values())}")
    print(f"   Максимальний ступінь: {max(degrees.values())}")
    
    max_degree = max(degrees.values())
    hub_stations = [station for station, degree in degrees.items() if degree == max_degree]
    print(f"\n Пересадочні вузли (станції з найбільшим ступенем {max_degree}):")
    for station in hub_stations:
        print(f"   - {station}")
    
    terminal_stations = [station for station, degree in degrees.items() if degree == 1]
    print(f"\n🚉 Кінцеві станції (ступінь = 1):")
    for station in terminal_stations:
        print(f"   - {station}")
    
    print(f"\n🔗 Зв'язність графа:")
    is_connected = nx.is_connected(G)
    print(f"   Граф є зв'язним: {'Так' if is_connected else 'Ні'}")
    
    if is_connected:
        avg_path_length = nx.average_shortest_path_length(G)
        print(f"   Середня довжина найкоротшого шляху: {avg_path_length:.2f}")
        
        diameter = nx.diameter(G)
        print(f"   Діаметр графа (найдовший найкоротший шлях): {diameter}")
    
    print(f"\n Аналіз центральності (топ-5 станцій):")
    
    degree_centrality = nx.degree_centrality(G)
    top_degree = sorted(degree_centrality.items(), key=lambda x: x[1], reverse=True)[:5]
    print(f"\n   Ступінь центральності:")
    for station, centrality in top_degree:
        print(f"      {station}: {centrality:.4f}")
    
    closeness_centrality = nx.closeness_centrality(G)
    top_closeness = sorted(closeness_centrality.items(), key=lambda x: x[1], reverse=True)[:5]
    print(f"\n   Центральність за близькістю:")
    for station, centrality in top_closeness:
        print(f"      {station}: {centrality:.4f}")
    
    betweenness_centrality = nx.betweenness_centrality(G)
    top_betweenness = sorted(betweenness_centrality.items(), key=lambda x: x[1], reverse=True)[:5]
    print(f"\n   Центральність за посередництвом:")
    for station, centrality in top_betweenness:
        print(f"      {station}: {centrality:.4f}")
    
    return degrees


def visualize_graph(G, red_line, blue_line, green_line):
    plt.figure(figsize=(16, 12))
    
    node_colors = []
    for node in G.nodes():
        if node in red_line and node in blue_line:
            node_colors.append('purple')
        elif node in red_line and node in green_line:
            node_colors.append('orange')
        elif node in blue_line and node in green_line:
            node_colors.append('cyan')
        elif node in red_line:
            node_colors.append('red')
        elif node in blue_line:
            node_colors.append('blue')
        elif node in green_line:
            node_colors.append('green')
        else:
            node_colors.append('gray')
    
    edge_colors = []
    for edge in G.edges(data=True):
        line = edge[2].get('line', 'gray')
        if line == 'red':
            edge_colors.append('red')
        elif line == 'blue':
            edge_colors.append('blue')
        elif line == 'green':
            edge_colors.append('green')
        elif line == 'transfer':
            edge_colors.append('purple')
        else:
            edge_colors.append('gray')
    
    pos = nx.spring_layout(G, k=2, iterations=50, seed=42)
    
    nx.draw(G, pos, 
            node_color=node_colors, 
            edge_color=edge_colors,
            with_labels=True, 
            node_size=500, 
            font_size=6,
            font_weight='bold',
            width=2)
    
    plt.title("Граф транспортної мережі метро Києва", fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.savefig('kyiv_metro_graph.png', dpi=150, bbox_inches='tight')
    plt.show()
    print("\n Граф збережено у файл 'kyiv_metro_graph.png'")


def main():
    G, red_line, blue_line, green_line = create_kyiv_metro_graph()
    
    analyze_graph(G)
    
    visualize_graph(G, red_line, blue_line, green_line)
    
    return G


if __name__ == "__main__":
    G = main()

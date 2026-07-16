import os
import osmnx as ox
import networkx as nx

ox.settings.use_cache = True
ox.settings.log_console = True

MAP_FILENAME = "la_victoria_lima.graphml"
DISTRICT_NAME = "La Victoria, Lima, Peru"

G =None

def load_graph():
    global G
    if G is not None:
        return G
    
    if os.path.exists(MAP_FILENAME):
        print(f"Loading local map from '{MAP_FILENAME}'...")
        
        G = ox.load_graphml(MAP_FILENAME)
    else:
        print(f"Downloading map for '{DISTRICT_NAME}' from OpenStreetMap (this may take a while)...")
        
        G = ox.graph_from_place(DISTRICT_NAME, network_type="drive")
        
        ox.save_graphml(G, MAP_FILENAME)
        print(f"Map saved successfully to '{MAP_FILENAME}'")
    
    return G

def calculate_shortest_path(start_lat: float, start_lon: float, end_lat: float, end_lon: float, algorithm: str = "dijkstra"):
    """
    Calcula la ruta más corta entre dos coordenadas geográficas sobre el grafo de calles.
    """
    graph = load_graph()
    start_node = ox.nearest_nodes(graph, X=start_lon, Y=start_lat)
    end_node = ox.nearest_nodes(graph, X=end_lon, Y=end_lat)
    
    try:
        if algorithm == "astar":
            path = nx.astar_path(graph, source=start_node, target=end_node, weight="length")
        else:
            path = nx.shortest_path(graph, source=start_node, target=end_node, weight="length")
            
        distance_meters = sum(ox.utils_graph.get_route_edge_attributes(graph, path, "length"))
        
        route_coordinates = []
        for node in path:
            node_data = graph.nodes[node]
            route_coordinates.append([node_data['y'], node_data['x']])
            
        return {
            "status": "success",
            "distance_meters": round(distance_meters, 2),
            "coordinates": route_coordinates
        }
        
    except nx.NetworkNoPath:
        return {
            "status": "error",
            "message": "Not found a viable route between the selected points."
        }

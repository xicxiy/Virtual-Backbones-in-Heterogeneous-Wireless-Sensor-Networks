import random
import math
import networkx as nx
import matplotlib.pyplot as plt


def convert_to_dict_format(G):
    # Initialize an empty dictionary to store the adjacency list
    graph_dict = {}

    # Iterate over all nodes in the graph
    for node in G.nodes():
        # Use G.successors(node) to get the list of nodes that 'node' points to
        graph_dict[node] = list(G.successors(node))

    return graph_dict



def generate_random_position(l):
    """Generate a random position within an l x l area."""
    return (random.uniform(0, l), random.uniform(0, l))


def euclidean_distance(pos1, pos2):
    """Calculate Euclidean distance between two points."""
    return math.sqrt((pos1[0] - pos2[0]) ** 2 + (pos1[1] - pos2[1]) ** 2)


def generate_connected_directed_graph(num_nodes, l, min_radius, max_radius):
    while True:
        G = nx.DiGraph()  # Initialize a directed graph
        positions = {i: generate_random_position(l) for i in range(1, num_nodes + 1)}
        radii = {i: random.uniform(min_radius, max_radius) for i in range(1, num_nodes + 1)}

        # Add nodes to the graph
        for node in range(1, num_nodes + 1):
            G.add_node(node)

        # Add directed edges based on transmission range
        for u in G.nodes:
            for v in G.nodes:
                if u != v:
                    distance = euclidean_distance(positions[u], positions[v])
                    if distance <= radii[u]:  # Node v is within the transmission range of node u
                        G.add_edge(u, v)

        # Check if the graph is strongly connected
        if nx.is_strongly_connected(G):
            break
    return convert_to_dict_format(G), convert_to_dict_format(G.reverse())
    # return G, positions, radii


def plot_graph(G, positions, radii):
    """Plot the graph with node positions and radii."""
    plt.figure(figsize=(8, 8))

    # Draw the graph
    nx.draw(G, pos=positions, with_labels=True, node_size=500, node_color='lightblue', font_size=10)

    # Draw transmission radius circles
    for node, (x, y) in positions.items():
        radius_circle = plt.Circle((x, y), radii[node], color='r', fill=False, linestyle='--')
        plt.gca().add_patch(radius_circle)

    plt.xlim(0, max(positions.values(), key=lambda p: p[0])[0] + 10)
    plt.ylim(0, max(positions.values(), key=lambda p: p[1])[1] + 10)
    plt.gca().set_aspect('equal', adjustable='box')
    plt.show()

# Example: Generate a strongly connected graph in a 100x100 area with 10 nodes
# Nodes have transmission radii between 10 and 30 units
# num_nodes = 10
# l = 100  # The area size (l x l)
# min_radius = 10
# max_radius = 30
# G, positions, radii = generate_connected_directed_graph(num_nodes, l, min_radius, max_radius)
#
# # Print the graph information
# print("Generated graph edges:", G.edges)
# print("Node positions:", positions)
# print("Node radii:", radii)
# print(list(G.successors(1)))
# GF = convert_to_dict_format(G)
# print(GF)
#
# # Plot the graph with transmission range circles
# plot_graph(G, positions, radii)

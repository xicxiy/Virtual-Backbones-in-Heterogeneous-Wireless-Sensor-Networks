# Function to build a tree from edge list and calculate its height
def build_tree_and_calculate_height(edges):
    # Create a dictionary to represent the tree
    tree = {}
    for parent, child in edges:
        if parent not in tree:
            tree[parent] = []
        tree[parent].append(child)

    # Function to calculate the height of the tree recursively
    def calculate_height(node):
        if node not in tree:
            return 1  # Leaf node
        else:
            # Calculate height of all children and take the max
            heights = [calculate_height(child) for child in tree[node]]
            return 1 + max(heights)  # Add 1 for the current node

    # Start from the root node, which is assumed to be the first element of the edges
    root = edges[0][0]
    return calculate_height(root)


# Given edges of the tree
# edges = [(3, 5), (3, 10), (3, 6), (3, 2), (3, 4), (5, 8), (5, 9), (10, 11), (6, 12), (2, 7)]

# Calculate the height of the tree
# tree_height = build_tree_and_calculate_height(edges)


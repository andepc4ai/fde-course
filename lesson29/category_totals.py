# Class 29: sales totals for a nested category tree, with recursion.
sales = {
    "Groceries": {"Rice": 1200, "Dal": 650,
                  "Oils": {"Sunflower": 900, "Groundnut": 400}},
    "Snacks": {"Biscuits": 300, "Namkeen": 250},
}

def total(node):
    if isinstance(node, int):
        return node
    return sum([total(child) for child in node.values()])

def show(node, depth=0):
    for name, child in node.items():
        print("  " * depth + f"{name}: {total(child)}")
        if isinstance(child, dict):
            show(child, depth + 1)

show(sales)
print("All sales:", total(sales))

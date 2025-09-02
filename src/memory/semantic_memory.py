import networkx as nx

class SemanticMemory:
    """Domain knowledge graph (starter with NetworkX)."""
    def __init__(self):
        self.g = nx.DiGraph()
        # Seed with minimal schema
        self.g.add_edge("Lead", "Campaign", relation="targeted_by")
        self.g.add_edge("Campaign", "Variant", relation="has_variant")
        self.g.add_edge("Lead", "Preference", relation="has")

    def relate(self, a: str, b: str, **attrs):
        self.g.add_edge(a, b, **attrs)

    def neighbors(self, a: str):
        return list(self.g.successors(a))

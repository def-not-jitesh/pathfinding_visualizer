class State:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if hasattr(self, "size_ok"):
            return

        self.size_ok = False
        self.dfs_run = False
        self.bfs_run = False
        self.astar_run = False
        self.starting_selected = False
        self.ending_selected = False
        self.create_walls = True
        self.select_nodes = True

        self.clear = []
        self.grid = []
        self.starting_node = (0, 0)
        self.ending_node = (0, 0)

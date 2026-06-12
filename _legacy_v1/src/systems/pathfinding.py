from .grid import Grid

class Pathfinder:
    def __init__(self, grid):
        self.grid = grid
    
    def get_waypoints(self):
        # Scan map for Start (4) and End (3)
        start_pos = None
        end_pos = None
        
        for row in range(self.grid.rows):
            for col in range(self.grid.cols):
                if self.grid.map_layout[row][col] == 4:
                    start_pos = (col, row)
                elif self.grid.map_layout[row][col] == 3:
                    end_pos = (col, row)
        
        if not start_pos: return []

        # Simple BFS or specific path tracing could work.
        # Since map is simple, we can just trace the '0' (Road) neighbors from Start.
        
        path = [start_pos]
        current = start_pos
        visited = {start_pos}
        
        while current != end_pos:
            found_next = False
            col, row = current
            
            # Check neighbors (Up, Down, Left, Right)
            neighbors = [(col+1, row), (col-1, row), (col, row+1), (col, row-1)]
            
            for next_pos in neighbors:
                ncol, nrow = next_pos
                if not self.grid.is_valid(ncol, nrow): continue
                if next_pos in visited: continue
                
                tile = self.grid.map_layout[nrow][ncol]
                # Walkable path (0) or Base (3)
                if tile == 0 or tile == 3:
                    path.append(next_pos)
                    visited.add(next_pos)
                    current = next_pos
                    found_next = True
                    break
                    
            if not found_next:
                print("Pathfinding broken! Endpoint unreachable.")
                break
                
        # Convert Grid Coords to Screen Coords (Center of Tile)
        screen_waypoints = []
        for (col, row) in path:
            iso_x, iso_y = self.grid.cart_to_iso(col, row)
            # Center it
            center_x = iso_x 
            center_y = iso_y + self.grid.tile_height // 2
            screen_waypoints.append((center_x, center_y))
            
        return screen_waypoints

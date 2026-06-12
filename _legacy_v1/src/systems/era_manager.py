class EraManager:
    def __init__(self):
        self.current_era = 1
        self.max_era = 3
        
    def advance_era(self):
        if self.current_era < self.max_era:
            self.current_era += 1
            print(f"ADVANCED TO ERA {self.current_era}")

    def get_enemy_health_multiplier(self):
        # Era 1: 1.0, Era 2: 2.0, Era 3: 4.0
        return 2 ** (self.current_era - 1)

    def get_enemy_speed_multiplier(self):
        # Slight speed increase per era
        return 1.0 + ((self.current_era - 1) * 0.2)

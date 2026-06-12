class Economy:
    def __init__(self):
        self.gold = 100
        self.lives = 20
        self.score = 0
        
    def can_afford(self, amount):
        return self.gold >= amount

    def spend(self, amount):
        if self.can_afford(amount):
            self.gold -= amount
            return True
        return False

    def earn(self, amount):
        self.gold += amount
        self.score += amount # Simple score logic

    def lose_life(self):
        self.lives -= 1
        return self.lives <= 0

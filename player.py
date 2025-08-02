class Player:
    def __init__(self, name, health=200, level=1, score=0):
        self.name = name
        self._health = health  # Use a private attribute for health
        self._level = level    # Use a private attribute for level
        self.score = score

    # GET HEALTH & SET HEALTH
    def _get_health(self):
        return self._health

    def _set_health(self, health):
        if health >= 0:
            self._health = health
        else:
            print("Health cannot be negative so 0")
            self._health = 0

    # GET LEVEL & SET LEVEL
    def _get_level(self):
        return self._level

    def _set_level(self, level):
        if level > 0:
            # Calculate the difference between the new level and the current level
            level_difference = level - self._level
            # Update the score based on the level difference
            self.score += level_difference * 100
            # Update the level
            self._level = level
        else:
            print("Level can't be zero !")
            self._level = 1

    # Use property to manage health and level
    health = property(_get_health, _set_health)
    level = property(_get_level, _set_level)

    def __str__(self):
        return f"Name = {self.name}, Health = {self.health}, Level = {self.level}, Score = {self.score}"



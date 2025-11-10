class Instrument:
    def __init__(self, name: str, difficulty: int):
        self.name = name
        self.difficulty = difficulty

    def __str__(self):
        return f"Instrument[{self.name}] (Difficulty: {self.difficulty})"

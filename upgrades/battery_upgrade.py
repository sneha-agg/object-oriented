class BatteryUpgrade:
    def __init__(self, uid, name, description, boost):
        self.id = uid
        self.name = name
        self.description = description
        self.boost = boost

    def apply(self, robot):
        robot._Robot__battery += self.boost
        print(f"{self.name} applied! Battery boosted by {self.boost}.")

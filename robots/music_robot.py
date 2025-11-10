from .robot_base import Robot
from .instruments.instrument_base import Instrument

class MusicRobot(Robot):
    def __init__(self, model, battery_capacity, max_memory):
        super().__init__(model, "Tier 2", battery_capacity, max_memory)
        self.__library = []
        self.__active_instrument = None

    def add_instrument(self, instrument: Instrument):
        self.__library.append(instrument)

    def play_instrument(self, name):
        for inst in self.__library:
            if inst.name == name:
                self.__active_instrument = inst
                print(f"{self.model} is now playing {inst.name}.")
                self.perform_task(f"Play {inst.name}", inst.difficulty, 5)
                return
        print("Instrument not found.")

    def calculate_performance(self):
        base = 5
        modifier = 1 + (len(self.__library) * 0.1)
        self._Robot__performance = round(base * modifier * 15, 2)
        return self._Robot__performance

from .robot_base import Robot
import math

class PioneerRobot(Robot):
    def __init__(self, model, battery_capacity, max_memory, efficiency, speed, stability):
        super().__init__(model, "Tier 1", battery_capacity, max_memory)
        self.__efficiency = efficiency
        self.__speed = speed
        self.__stability = stability

    def calculate_performance(self):
        base = 5
        performance = round(base * ((math.pi + self.__efficiency) * 10) * 1.2, 2)
        self._Robot__performance = performance
        return performance

    def drive(self):
        print(f"{self.model} zooms ahead with speed {self.__speed}!")

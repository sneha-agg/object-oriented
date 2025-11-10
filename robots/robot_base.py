from abc import ABC, abstractmethod
import math

class Robot(ABC):
    def __init__(self, model: str, tier: str, battery_capacity: int, max_memory: int):
        self.__model = model
        self.__tier = tier
        self.__performance = 5
        self.__battery = battery_capacity
        self.__battery_capacity = battery_capacity
        self.__memory_used = 0
        self.__max_memory = max_memory
        self.__temperature = 25
        self.__low_power_mode = False
        self.__upgrades = []
        self.__task_log = []

    def model(self): return self.__model

    def battery(self): return self.__battery

    def performance(self): return self.__performance

    def calculate_performance(self):
        pass

    def perform_task(self, name: str, load: int, memory_req: int):
        if self.__battery < load:
            print(f"{self.__model} has insufficient battery to perform {name}.")
            return False
        if self.__memory_used + memory_req > self.__max_memory:
            print(f"{self.__model} has insufficient memory for {name}.")
            return False

        self.__battery -= load
        self.__memory_used += memory_req
        self.__temperature = round(self.__temperature + load * 4.55, 2)
        self.__task_log.append(name)
        self.calculate_performance()
        print(f"{self.__model} successfully performed {name}.")
        return True

    def recalibrate(self):
        self.__battery = self.__battery_capacity
        self.__memory_used = 0
        self.__temperature = 25
        self.__low_power_mode = False
        self.calculate_performance()
        print(f"{self.__model} recalibrated successfully.")

    def __str__(self):
        return f"Robot[{self.__model}] | Tier: {self.__tier} | Perf: {self.__performance}"

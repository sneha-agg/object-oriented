from robots.pioneer_robot import PioneerRobot
from robots.music_robot import MusicRobot
from robots.instruments.guitar import Guitar
from upgrades.battery_upgrade import BatteryUpgrade

def main():
    print("=== Robot Workshop Demo ===")

    p_robot = PioneerRobot("PioneerX", 100, 50, 0.8, 12, 0.95)
    m_robot = MusicRobot("MelodyBot", 80, 40)

    guitar = Guitar("Electric Guitar", difficulty=3)
    m_robot.add_instrument(guitar)
    m_robot.play_instrument("Electric Guitar")

    upgrade = BatteryUpgrade(1, "SuperBattery", "Increases battery life", 20)
    upgrade.apply(p_robot)

    p_robot.perform_task("Drive", 10, 5)
    p_robot.recalibrate()


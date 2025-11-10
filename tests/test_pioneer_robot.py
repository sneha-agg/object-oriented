from robots.pioneer_robot import PioneerRobot

def test_drive_and_performance():
    bot = PioneerRobot("PioneerX", 100, 50, efficiency=0.8, speed=10, stability=0.9)
    bot.drive()
    result = bot.calculate_performance()
    assert result > 0

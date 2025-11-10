from .instrument_base import Instrument

class Guitar(Instrument):
    def __init__(self, name, difficulty):
        super().__init__(name, difficulty)

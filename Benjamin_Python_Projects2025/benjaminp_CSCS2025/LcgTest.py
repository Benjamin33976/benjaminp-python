
import random
import datetime

class Lcg:
    def __init__(self, min1 = 1, max1 = 50):
        self._multiplier = 75
        self._current = datetime.datetime.now().microsecond
        self._increment = 74
        self._modulus = 2**16 + 1   
        self.min = min1
        self.max = max1    
    
    def _Lcg(self):
        self._current = datetime.datetime.now().microsecond
        return self._current
    
    def _compute(self):
        self._current = (self._multiplier *self._current+ self._increment)% self._modulus
    
    def next(self):
        self._compute()
        return self._current / self._modulus
    
    def next (self, min, max):
        self._compute()
        self._scaled = self._current / self._modulus * (self.max - self.min) + self.min
        return self._scaled


from car import Car

class CarBuilder:
    def __init__(self):
        self.car = Car()

    def set_engine(self, e):
        self.car.engine = e
        return self

    def set_transmission(self, t):
        self.car.transmission = t
        return self

    def add_interior(self, i):
        self.car.interior.append(i)
        return self

    def add_exterior(self, e):
        self.car.exterior.append(e)
        return self

    def add_safety(self, s):
        self.car.safety.append(s)
        return self

    def build(self):
        if self.car.engine is None or self.car.transmission is None:
            raise Exception("Engine si Transmission sunt obligatorii")
        return self.car
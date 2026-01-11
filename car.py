class Car:
    def __init__(self):
        self.engine = None
        self.transmission = None
        self.interior = []
        self.exterior = []
        self.safety = []

    def info(self):
        return f"""
Engine: {self.engine}
Transmission: {self.transmission}
Interior: {self.interior}
Exterior: {self.exterior}
Safety: {self.safety}
"""
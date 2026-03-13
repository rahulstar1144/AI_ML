class Student:
    def __init__(self, marks):
        self._marks = marks   # internal variable (convention: _ means private)

    @property
    def marks(self):
        print("Getting marks...")
        return self._marks

    @marks.setter
    def marks(self, value):
        if value < 0 or value > 100:
            raise ValueError("Marks must be between 0 and 100")
        print("Setting marks...")
        self._marks = value

s = Student(85)

print(s.marks)      # No parentheses!
s.marks = 95        # Calls setter
print(s.marks)
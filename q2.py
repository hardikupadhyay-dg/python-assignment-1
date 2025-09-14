class Person:
    def get_gender(self):
        raise NotImplementedError("Subclass must implement this method")

class Male(Person):
    def get_gender(self):
        return "Male"

class Female(Person):
    def get_gender(self):
        return "Female"


# Example usage
if __name__ == "__main__":
    m = Male()
    f = Female()

    print(m.get_gender())
    print(f.get_gender())






















from S1E7 import Baratheon, Lannister


class King(Baratheon, Lannister):
    """Representing the King."""

    def __init__(self, first_name):
        """Initialize a king using the Baratheon family defaults."""
        Baratheon.__init__(self, first_name)
        self.__dict__["hair"] = self.__dict__.pop("hairs")

    @property
    def eyes(self):
        """Return the king's eye color."""
        return self.__dict__["eyes"]

    @eyes.setter
    def eyes(self, value):
        """Set the king's eye color."""
        self.__dict__["eyes"] = value

    @property
    def hairs(self):
        """Return the king's hair color."""
        if "hairs" in self.__dict__:
            return self.__dict__["hairs"]
        return self.__dict__["hair"]

    @hairs.setter
    def hairs(self, value):
        """Set the king's hair color."""
        self.__dict__.pop("hair", None)
        self.__dict__["hairs"] = value

    def get_eyes(self):
        """Get the king's eye color through its property."""
        return self.eyes

    def set_eyes(self, value):
        """Update the king's eye color through its property."""
        self.eyes = value

    def get_hairs(self):
        """Get the king's hair color through its property."""
        return self.hairs

    def set_hairs(self, value):
        """Update the king's hair color through its property."""
        self.hairs = value


def test() -> None:
    """Test."""
    Joffrey = King("Joffrey")
    print(Joffrey.__dict__)
    Joffrey.set_eyes("blue")
    Joffrey.set_hairs("light")
    print(Joffrey.get_eyes())
    print(Joffrey.get_hairs())
    print(Joffrey.__dict__)


if __name__ == "__main__":
    test()

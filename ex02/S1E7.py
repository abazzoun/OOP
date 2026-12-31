from S1E9 import Character


class Baratheon(Character):
    """Representing the Baratheon family."""

    def __init__(
            self,
            first_name: str,
            is_alive: bool = True,
            family_name: str = "Baratheon",
            eyes: str = "brown",
            hairs: str = "dark"
    ):
        """Your docstring for Constructor"""
        Character.__init__(self, first_name, is_alive)
        self.family_name = family_name
        self.eyes = eyes
        self.hairs = hairs

    def __str__(self) -> str:
        """Your docstring for __str__"""
        return (
            f"Vector: ('{self.family_name}', "
            f"'{self.eyes}', '{self.hairs}')"
        )

    def __repr__(self) -> str:
        """Your docstring for __repr__"""
        return (
            f"Vector: ('{self.family_name}', "
            f"'{self.eyes}', '{self.hairs}')"
        )

    def die(self) -> None:
        """Your docstring for Method"""
        if self.is_alive:
            self.is_alive = False


class Lannister(Character):
    """Representing the Lannister family."""

    def __init__(
        self,
        first_name: str,
        is_alive: bool = True,
        family_name: str = "Lannister",
        eyes: str = "blue",
        hairs: str = "light"
    ):
        """Your docstring for Constructor"""
        Character.__init__(self, first_name, is_alive)
        self.family_name = family_name
        self.eyes = eyes
        self.hairs = hairs

    @classmethod
    def create_lannister(cls, first_name: str, is_alive: bool = True):
        """Create Lannister by classmethod."""
        return cls(first_name, is_alive)

    def __str__(self) -> str:
        """Your docstring for __str__"""
        return (
            f"Vector: ('{self.family_name}', "
            f"'{self.eyes}', '{self.hairs}')"
        )

    def __repr__(self) -> str:
        """Your docstring for __repr__"""
        return (
            f"Vector: ('{self.family_name}', "
            f"'{self.eyes}', '{self.hairs}')"
        )

    def die(self) -> None:
        """Your docstring for Method"""
        if self.is_alive:
            self.is_alive = False


def test():
    """Test."""
    Robert = Baratheon("Robert")
    print(Robert.__dict__)
    print(Robert.__str__)
    print(Robert.__repr__)
    print(Robert.is_alive)
    Robert.die()
    print(Robert.is_alive)
    print(Robert.__doc__)
    print("---")
    Cersei = Lannister("Cersei")
    print(Cersei.__dict__)
    print(Cersei.__str__)
    print(Cersei.is_alive)
    print("---")
    Jaine = Lannister.create_lannister("Jaine", True)
    print(
        f"Name : {Jaine.first_name, type(Jaine).__name__}"
        f", Alive : {Jaine.is_alive}"
    )


if __name__ == "__main__":
    test()

class calculator:
    """Provide static arithmetic operations for pairs of vectors."""

    @staticmethod
    def dotproduct(V1: list[float], V2: list[float]) -> None:
        """Print the dot product of two vectors."""
        result = sum([x * y for x, y in zip(V1, V2)])
        print("Dot product is: ", result)

    @staticmethod
    def add_vec(V1: list[float], V2: list[float]) -> None:
        """Print the element-wise sum of two vectors."""
        result = [float(x) + float(y) for x, y in zip(V1, V2)]
        print("Add Vector is : ", result)

    @staticmethod
    def sous_vec(V1: list[float], V2: list[float]) -> None:
        """Print the element-wise difference of two vectors."""
        result = [float(x) - float(y) for x, y in zip(V1, V2)]
        print("Sous Vector is: ", result)


def test() -> None:
    """Test."""
    a = [5, 10, 2]
    b = [2, 4, 3]
    calculator.dotproduct(a, b)
    calculator.add_vec(a, b)
    calculator.sous_vec(a, b)


if __name__ == "__main__":
    test()

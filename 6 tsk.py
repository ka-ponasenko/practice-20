class RomanNumber:
    """Class for working with Roman numerals."""
    
    def __init__(self, value) -> None:
        """
        Initialize Roman numeral with either a string or an integer.
        
        Parameters:
            value: string with Roman numeral or integer number
        """
        if isinstance(value, str):
            if self.is_roman(value):
                self.rom_value = value
                self.int_value = self._roman_to_int(value)
            else:
                print('error')
                self.rom_value = None
                self.int_value = None
        elif isinstance(value, int):
            if self.is_int(value):
                self.int_value = value
                self.rom_value = self._int_to_roman(value)
            else:
                print('error')
                self.rom_value = None
                self.int_value = None
        else:
            print('error')
            self.rom_value = None
            self.int_value = None
    
    def _roman_to_int(self, roman: str) -> int:
        """Convert Roman numeral to integer."""
        digits = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
        result = 0
        prev = 0
        for ch in reversed(roman):
            curr = digits[ch]
            result += curr if curr >= prev else -curr
            prev = curr
        return result
    
    def _int_to_roman(self, num: int) -> str:
        """Convert integer to Roman numeral."""
        values = [
            (1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'),
            (100, 'C'), (90, 'XC'), (50, 'L'), (40, 'XL'),
            (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')
        ]
        result = ""
        for val, roman in values:
            while num >= val:
                result += roman
                num -= val
        return result
    
    def decimal_number(self) -> int | None:
        """Return decimal value."""
        return self.int_value
    
    def roman_number(self) -> str | None:
        """Return Roman numeral string."""
        return self.rom_value
    
    def __repr__(self) -> str:
        """String representation."""
        return "None" if self.rom_value is None else self.rom_value
    
    def __add__(self, other):
        """Addition operator."""
        if self.int_value is None or other.int_value is None:
            return RomanNumber(0)
        result = self.int_value + other.int_value
        return RomanNumber(result)
    
    def __sub__(self, other):
        """Subtraction operator."""
        if self.int_value is None or other.int_value is None:
            return RomanNumber(0)
        result = self.int_value - other.int_value
        return RomanNumber(result)
    
    def __mul__(self, other):
        """Multiplication operator."""
        if self.int_value is None or other.int_value is None:
            return RomanNumber(0)
        result = self.int_value * other.int_value
        return RomanNumber(result)
    
    def __truediv__(self, other):
        """Division operator."""
        if self.int_value is None or other.int_value is None or other.int_value == 0:
            return RomanNumber(0)
        result = self.int_value // other.int_value
        return RomanNumber(result)
    
    def __floordiv__(self, other):
        """Floor division operator."""
        if self.int_value is None or other.int_value is None or other.int_value == 0:
            return RomanNumber(0)
        result = self.int_value // other.int_value
        return RomanNumber(result)
    
    def __mod__(self, other):
        """Modulo operator."""
        if self.int_value is None or other.int_value is None or other.int_value == 0:
            return RomanNumber(0)
        result = self.int_value % other.int_value
        return RomanNumber(result)
    
    def __pow__(self, other):
        """Power operator."""
        if self.int_value is None or other.int_value is None:
            return RomanNumber(0)
        result = self.int_value ** other.int_value
        return RomanNumber(result)
    
    def __iadd__(self, other):
        """In-place addition operator."""
        if self.int_value is None or other.int_value is None:
            return RomanNumber(0)
        result = self.int_value + other.int_value
        return RomanNumber(result)
    
    def __isub__(self, other):
        """In-place subtraction operator."""
        if self.int_value is None or other.int_value is None:
            return RomanNumber(0)
        result = self.int_value - other.int_value
        return RomanNumber(result)
    
    def __imul__(self, other):
        """In-place multiplication operator."""
        if self.int_value is None or other.int_value is None:
            return RomanNumber(0)
        result = self.int_value * other.int_value
        return RomanNumber(result)
    
    def __itruediv__(self, other):
        """In-place division operator."""
        if self.int_value is None or other.int_value is None or other.int_value == 0:
            return RomanNumber(0)
        result = self.int_value // other.int_value
        return RomanNumber(result)
    
    def __ifloordiv__(self, other):
        """In-place floor division operator."""
        if self.int_value is None or other.int_value is None or other.int_value == 0:
            return RomanNumber(0)
        result = self.int_value // other.int_value
        return RomanNumber(result)
    
    def __imod__(self, other):
        """In-place modulo operator."""
        if self.int_value is None or other.int_value is None or other.int_value == 0:
            return RomanNumber(0)
        result = self.int_value % other.int_value
        return RomanNumber(result)
    
    @staticmethod
    def is_roman(value: str) -> bool:
        """Check if string is a valid Roman numeral."""
        if not value:
            return False
        for ch in value:
            if ch not in 'IVXLCDM':
                return False
        for i in range(len(value) - 3):
            if value[i] == value[i+1] == value[i+2] == value[i+3]:
                return False
        for i in range(len(value) - 1):
            if value[i] in 'VLD' and value[i] == value[i+1]:
                return False
        return True
    
    @staticmethod
    def is_int(value: int) -> bool:
        """Check if integer can be represented as Roman numeral (1-3999)."""
        if not isinstance(value, int):
            return False
        return 1 <= value <= 3999


if __name__ == "__main__":
    a = RomanNumber('XI')
    b = RomanNumber('VII')
    c = a + b
    print(c)
    d = RomanNumber('XII')
    print(c - d)
    e = RomanNumber('XXXIV')
    f = e * a
    print(f)
    print(f / RomanNumber('II'))
    g = f / b
    print(g.rom_value)
    print(f // b)
    print(f % b)
    print(RomanNumber('II') ** RomanNumber('X'))
    a -= b
    print(a)
    b += RomanNumber('XX')
    print(b)
    b /= RomanNumber('III')
    print(b)
    b *= a
    print(b)
    b /= RomanNumber('X')
    print(b)
    e //= RomanNumber('X')
    print(e)
    e %= RomanNumber('II')
    print(e)
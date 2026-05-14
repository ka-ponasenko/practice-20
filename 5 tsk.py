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
    
    def _roman_to_int(self, roman: str) -> int:
        """
        Convert Roman numeral to integer.
        
        Parameters:
            roman: string with Roman numeral
        
        Returns:
            integer value
        """
        digits = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
        result = 0
        prev = 0
        for ch in reversed(roman):
            curr = digits[ch]
            result += curr if curr >= prev else -curr
            prev = curr
        return result
    
    def _int_to_roman(self, num: int) -> str:
        """
        Convert integer to Roman numeral.
        
        Parameters:
            num: integer value
        
        Returns:
            string with Roman numeral
        """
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
        """
        Return decimal value of the Roman numeral.
        
        Returns:
            integer value or None
        """
        return self.int_value
    
    def roman_number(self) -> str | None:
        """
        Return Roman numeral string.
        
        Returns:
            string with Roman numeral or None
        """
        return self.rom_value
    
    def __repr__(self) -> str:
        """
        String representation of the object.
        
        Returns:
            Roman numeral string or 'None'
        """
        return "None" if self.rom_value is None else self.rom_value
    
    @staticmethod
    def is_roman(value: str) -> bool:
        """
        Check if string is a valid Roman numeral.
        
        Parameters:
            value: string to check
        
        Returns:
            True if valid, False otherwise
        """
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
        """
        Check if integer can be represented as Roman numeral (1-3999).
        
        Parameters:
            value: integer to check
        
        Returns:
            True if valid, False otherwise
        """
        if not isinstance(value, int):
            return False
        return 1 <= value <= 3999


if __name__ == "__main__":
    num_1 = RomanNumber(214)
    print(num_1.int_value)
    print(num_1.roman_number())
    print(num_1.rom_value)
    print(num_1)
    
    num_2 = RomanNumber(5690)
    print(num_2.int_value)
    
    num_3 = RomanNumber('DXCVII')
    print(num_3.int_value)
    print(num_3.rom_value)
    print(num_3)
    
    print(RomanNumber.is_int(-614))
    print(RomanNumber.is_int(3758))
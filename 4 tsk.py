class RomanNumber:
    """Class for working with Roman numerals"""
    
    def __init__(self, rom_value: str) -> None:
        """
        Initialize a Roman numeral object.
        
        Args:
            rom_value: String containing a Roman numeral
        """
        if self.is_roman(rom_value):
            self.rom_value = rom_value
        else:
            print('error')
            self.rom_value = None
    
    def decimal_number(self) -> int | None:
        """
        Convert Roman numeral to decimal.
        
        Returns:
            Integer decimal value or None if Roman numeral is invalid
        """
        if self.rom_value is None:
            return None
        
        digits = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
        result = 0
        prev = 0
        
        for ch in reversed(self.rom_value):
            curr = digits[ch]
            result += curr if curr >= prev else -curr
            prev = curr
        
        return result
    
    def __repr__(self) -> str:
        """
        String representation for printing and debugging.
        
        Returns:
            Roman numeral string or 'None' if invalid
        """
        return "None" if self.rom_value is None else self.rom_value
    
    @staticmethod
    def is_roman(value: str) -> bool:
        """
        Check if a string is a valid Roman numeral.
        
        Args:
            value: String to validate
        
        Returns:
            True if valid Roman numeral, False otherwise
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


if __name__ == "__main__":
    num_1 = RomanNumber('VI')
    print(num_1.rom_value)
    print(num_1.decimal_number())
    print(num_1)
    
    num_2 = RomanNumber('IIII')
    print(num_2.rom_value)
    
    num_3 = RomanNumber('XXIV')
    print(num_3.decimal_number())
    
    num_4 = RomanNumber('QER2')
    
    nums = []
    nums.append(num_1)
    nums.append(num_2)
    nums.append(num_3)
    nums.append(num_4)
    print(nums)
    
    print(RomanNumber.is_roman('MMMCMLXXXVI'))
    print(RomanNumber.is_roman('MMМMMLXXXVI'))
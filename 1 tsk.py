"Опишите класс окружности Circle. Класс должен содержать атрибут класса all_circles со списком всех экземпляров этого класса. "
"Экземпляр класса может быть инициализирован необязательным параметром - радиусом. "
"В случае, если параметр не задан, экземпляр создается с единичным радиусом. "
"Класс должен иметь атрибут класса pi  (со значением 3.1415). Метод area() должен возвращать площадь круга. "
"Так же, опишите статический метод total_area(), который возвращает суммарную площадь всех экземпляров класса Circle"


class Circle:
    pi = 3.1415
    all_circles = []
    
    def __init__(self, radius=None):
        if radius is None:
            self.radius = 1
        else:
            self.radius = radius
        Circle.all_circles.append(self.radius)
    
    def area(self):
        return Circle.pi * self.radius ** 2
    
    @staticmethod
    def total_area():
        total = 0
        for radius in Circle.all_circles:
            total += Circle.pi * radius ** 2
        return total
    

if __name__ == "__main__":
    c1 = Circle()
    c2 = Circle(7)
    c3 = Circle(5)
    
    print(c2.area())
    print(c3)
    print(Circle.pi)
    print(Circle.all_circles)
    print(Circle.total_area())
    print(len(c3.__class__.all_circles))
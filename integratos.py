class BaseIntegrator:
    """
    Батьківський клас-інтегратор

    """
    def __init__(self, func: function, a:int, b:int, order=None):
        """
        Конструктор батьківського класу 
            
        """
        pass
    
    @staticmethod
    def validate_bounds(a, b):
        """
        Перевірка коректності меж інтегрування
            
        """
        pass

    @classmethod
    def from_dict(cls, func, params):
        """
        Альтернативний конструктор класу зі словника, в params очікуються межі інтегрування
            
        """
        pass

    def integrate(self, n):
       pass

    def adaptive_integrate(self, eps):
        """
        Реалізовує адаптивне (уточнювальне) інтегрування, враховуючи помилку
        і подвоюючи кількість вузлів сітки 
            
        """
        pass



class RectangleIntegrator(BaseIntegrator):
    """
    Метод прямокутників 
        
    """
    def __init__(self, func, a, b):
        pass

    def __str__(self):
        """
        Магічний метод для рядкового представлення екземпляру класа

        """
        pass

    def integrate(self, n):
        """
        Перевизначаємо метод integrate() батьківського класу для реалізації метода прямокутників 
            
        """
        pass 


class TrapezoidIntegrator(BaseIntegrator):
    """
    Метод трапецій 
        
    """
    def __init__(self, func, a, b):
        pass

    def __str__(self):
        """
        Магічний метод для рядкового представлення екземпляру класа

        """
        pass

    def integrate(self, n):
        """
        Перевизначаємо метод integrate() батьківського класу для реалізації метода трапецій 
            
        """
        pass


class SimpsonIntegrator(BaseIntegrator):
    """
    Метод Сімпсона 
        
    """
    def __init__(self, func, a, b):
        pass 

    def __str__(self):
        """
        Магічний метод для рядкового представлення екземпляру класа

        """
        pass

    def integrate(self, n):
        """
        Перевизначаємо метод integrate() батьківського класу для реалізації метода Сімпсона 
            
        """
        pass
class BaseIntegrator:
    """
    Батьківський клас-інтегратор

    """
    def __init__(self, func: function, a:float, b:float, order=None):
        """
        Конструктор батьківського класу 
            
        """
        self.func=func
        self.a=a
        self.b=b
        self.order=order
        
    @staticmethod
    def validate_bounds(a, b):
        """
        Перевірка коректності меж інтегрування
            
        """
        return a<b
    
    @classmethod
    def from_dict(cls, func, params):
        """
        Альтернативний конструктор класу зі словника, в params очікуються межі інтегрування
            
        """
        return cls(func, params['a'], params['b'])
    
    def integrate(self, n):
       pass

    def adaptive_integrate(self, eps):
        """
        Реалізовує адаптивне (уточнювальне) інтегрування, враховуючи помилку
        і подвоюючи кількість вузлів сітки 
            
        """
        n=2
        delta=(x:=self.integrate(2*n))-(I:=self.integrate(n))/(2**(self.order)-1)
        print(f'n = {n} -> I = {I}\n')
        while abs(delta)>=eps:
            delta=((x:=self.integrate(2*n))-(self.integrate(n)))/(2**(self.order)-1)
            print(f'n = {2*n} -> I = {x}\n')
            n *= 2
        print(f'Уточнений результат: {x+delta} (n_min = {n}, похибка ~ {delta:.2e})\n')
        return x+delta



class RectangleIntegrator(BaseIntegrator):
    """
    Метод прямокутників 
        
    """
    def __init__(self, func, a, b):
        super().__init__(func, a, b)
        self.order=2
        self.method_name='Rectangle method'

    def __str__(self):
        """
        Магічний метод для рядкового представлення екземпляру класа

        """
        return f'\nМетод прямокутників на відрізку [{self.a}, {self.b}] (порядок точності h^2)\n'
    
    def integrate(self, n):
        """
        Перевизначаємо метод integrate() батьківського класу для реалізації метода прямокутників 
            
        """
        h=(self.b-self.a)/n
        I=0
        x=self.a
        for i in range(0, n):
            I+=h*self.func(x+h/2)
            x+=h
        return I

class TrapezoidIntegrator(BaseIntegrator):
    """
    Метод трапецій 
        
    """
    def __init__(self, func, a, b):
        super().__init__(func, a, b)
        self.order=2
        self.method_name='Trapezoid method'

    def __str__(self):
        """
        Магічний метод для рядкового представлення екземпляру класа

        """
        return f'\nМетод трапецій на відрізку [{self.a}, {self.b}] (порядок точності h^2)\n'
    
    def integrate(self, n):
        """
        Перевизначаємо метод integrate() батьківського класу для реалізації метода трапецій 
            
        """
        h=(self.b-self.a)/n
        I=h*(self.func(self.a)+self.func(self.b))/2
        x=self.a
        for i in range(1, n):
            I+=h*self.func(x+h)
            x+=h
        return I
    

class SimpsonIntegrator(BaseIntegrator):
    """
    Метод Сімпсона 
        
    """
    def __init__(self, func, a, b):
        super().__init__(func, a, b)
        self.order=4
        self.method_name='Simpson method'

    def __str__(self):
        """
        Магічний метод для рядкового представлення екземпляру класа

        """
        return f'\nМетод Сімпсона на відрізку [{self.a}, {self.b}] (порядок точності h^4)\n'
    
    def integrate(self, n):
        """
        Перевизначаємо метод integrate() батьківського класу для реалізації метода Сімпсона 
            
        """
        h = (self.b - self.a) / n
        I = h * (self.func(self.a) + self.func(self.b))
        first_sum = h * sum([self.func(self.a + i * h) for i in range(1, n, 2)])
        second_sum = h * sum([self.func(self.a  + i * h) for i in range(2, n-1, 2)])
        I += 4 * first_sum + 2 * second_sum
        I /= 3
        return I
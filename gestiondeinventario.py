from abc import ABC, abstractmethod

# Clase abstracta que representa un producto genérico
class Producto(ABC):
    def __init__(self, nombre, precio, stock):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    @abstractmethod
    def mostrar_info(self):
        """
        Método abstracto que cada subclase debe implementar
        para mostrar información del producto.
        """
        pass

    @abstractmethod
    def calcular_descuento(self):
        """
        Método abstracto para calcular un descuento según
        las reglas de cada tipo de producto.
        """
        pass


# Subclase concreta que representa un producto electrónico
class Electronico(Producto):
    def __init__(self, nombre, precio, stock, garantia):
        super().__init__(nombre, precio, stock)
        self.garantia = garantia  # garantía en meses

    def mostrar_info(self):
        print(f"[ELECTRÓNICO] {self.nombre} - Precio: ${self.precio} - Stock: {self.stock} - Garantía: {self.garantia} meses")

    def calcular_descuento(self):
        # Descuento del 10% si el precio supera 1000
        if self.precio > 1000:
            return self.precio * 0.10
        return 0


# Programa principal para demostrar uso del sistema
def main():
    # Lista de productos electrónicos (referencias de tipo Producto)
    inventario = [
        Electronico("Laptop Gamer", 1500, 8, 24),
        Electronico("Smartphone", 950, 15, 12),
        Electronico("Tablet", 1100, 12, 18)
    ]

    print("📦 Inventario de Electrónicos:\n")

    for producto in inventario:
        # Polimorfismo en acción: aunque el tipo es Producto,
        # se ejecuta el método de la subclase Electronico
        producto.mostrar_info()
        descuento = producto.calcular_descuento()
        print(f"→ Descuento aplicable: ${descuento:.2f}\n")


# Punto de entrada del programa
if __name__ == "__main__":
    main()

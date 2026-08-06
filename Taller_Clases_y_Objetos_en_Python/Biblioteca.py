class libro:
    def __init__(self, titulo: str, autor: str, paginas: int):
        """
        Constructor de la clase libro
        Args:
            titulo (str):  (El titulo del libro)
            autor (str) : (El nombre del autor del libro)
            paginas (int) : (El numero de paginas del libro)
        """
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas
        self.disponible = True

    def prestar(self) -> str:
        """ Cambia el estado a false si está disponible, o avisa si ya fue prestado. """
        if self.disponible:
            self.disponible = False
            return f"El libro {self.titulo} ha sido prestado"
        else:
            return f"El libro {self.titulo} ya fue prestado"
    
    def devolver(self) -> str:
        """ Cambia el estado a true si no estaba disponible, o avisa si ya estaba disponible. """
        if not self.disponible:
            self.disponible = True
            return f"El libro {self.titulo} ha sido devuelto"
        else:
            return f"El libro {self.titulo} ya estaba disponible"
    
    def informacion(self) -> str:
        """ Devuelve la informacion del libro. """
        estado = "disponible" if self.disponible else "prestado"
        return f"El libro {self.titulo} de {self.autor} tiene {self.paginas} paginas y está {estado}"

def main():
    libro1 = libro("El principito", "Antoine de Saint-Exupéry", 120)
    libro2 = libro("La divina comedia", "Dante Alighieri", 140)

    print("Información de los libros: ")
    print(libro1.informacion())
    print()
    print(libro2.informacion())
    print()

    print("Prestamos de los libros: ")
    print()
    print(libro1.prestar())
    print(libro2.prestar())
    print()

    print("Intento de préstamo de libros ya prestados")
    print(libro1.prestar())
    print()

    print("Información después del préstamo")
    print(libro1.informacion())
    print()

    print("Devolución de libros")
    print(libro1.devolver())
    print()

    print("Intento de devolución de libros ya disponibles")
    print(libro1.devolver())
    print()

    print("Información final de los libros")
    print(libro1.informacion())
    print()
    print(libro2.informacion())

if __name__ == "__main__":
    main()
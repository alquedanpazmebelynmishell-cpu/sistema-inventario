from modelos.producto import Producto


class Inventario:
    def __init__(self):
        self.productos = []

    def añadir_producto(self, producto):
        for p in self.productos:
            if p.get_id() == producto.get_id():
                print("ID repetido. No se puede añadir.")
                return

        self.productos.append(producto)
        print("Producto añadido correctamente.")

    def eliminar_producto(self, id_producto):
        for p in self.productos:
            if p.get_id() == id_producto:
                self.productos.remove(p)
                print("Producto eliminado.")
                return

        print("Producto no encontrado.")

    def actualizar_producto(self, id_producto, nueva_cantidad, nuevo_precio):
        for p in self.productos:
            if p.get_id() == id_producto:
                p.set_cantidad(nueva_cantidad)
                p.set_precio(nuevo_precio)
                print("Producto actualizado.")
                return

        print("Producto no encontrado.")

    def buscar_producto(self, nombre):
        encontrados = []
        for p in self.productos:
            if nombre.lower() in p.get_nombre().lower():
                encontrados.append(p)

        return encontrados

    def mostrar_todos(self):
        if not self.productos:
            print("Inventario vacío.")
        else:
            for p in self.productos:
                print(p)

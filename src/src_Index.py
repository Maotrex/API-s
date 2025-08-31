
from flask import Flask, request, jsonify
import json

app = Flask(__name__)


def LoadProductos():
    with open('ListaProductos.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
        return data["productos"]


@app.route('/')
def home():
    return "Bienvenido a la aplicacion del supermercado"


@app.route('/productos', methods=['GET'])
def productos():

    productos = LoadProductos()  # Carga la lista de productos desde el archivo JSON
    # Obtiene el parametro 'id' de la URL si se proporciona
    id = request.args.get('id', type=int)

    if id is not None and id < 1:  # Valida que el ID sea un entero positivo
        return "El ID ingresado no es valido", 400

    if id is not None:
        # Buscar el producto por ID
        # Busca el producto con el ID especificado en la lista de productos
        producto = next((p for p in productos if p['id'] == id), None)
        if producto:
            # Devuelve el producto encontrado en formato JSON
            return jsonify(producto)
        else:
            return "Producto no encontrado", 404

    return jsonify(productos)


@app.route('/productos/nuevo_producto', methods=['POST'])
def agregar_producto():
    productos = LoadProductos()
    # Adquiere los datos del nuevo producto desde el cuerpo de la solicitud en formato JSON
    nuevo_producto = request.get_json()

    if not nuevo_producto:
        return "No se proporcionaron datos para el nuevo producto", 400

    # Agrega el nuevo producto a la lista de productos
    productos.append(nuevo_producto)

    # guarda la lista actualizada de productos en el archivo JSON
    with open('ListaProductos.json', 'w', encoding='utf-8') as f:
        json.dump({"productos": productos}, f, ensure_ascii=False, indent=4)

    return jsonify(nuevo_producto), 201


@app.route('/productos/<int:id>', methods=['DELETE'])
def eliminar_producto(id):
    productos = LoadProductos()

    if id is not None and id < 1:
        return "El ID ingresado no es valido", 400
    producto = next((p for p in productos if p['id'] == id), None)
    if producto:
        productos.remove(producto)
        with open('ListaProductos.json', 'w', encoding='utf-8') as f:
            json.dump({"productos": productos}, f,
                      ensure_ascii=False, indent=4)
        return jsonify(producto)
    else:
        return "Producto no encontrado", 404


if __name__ == '__main__':
    app.run(debug=True)

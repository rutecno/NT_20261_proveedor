import pandas as pd

from utils.HU_proveedoresSimulacion import generar_proveedores
from utils.HU3_limpiezaProveedores import limpiar_proveedores


def crear_proveedor(data_frame, nombre, telefono=None, email=None):
    nuevo_id = int(data_frame["id_proveedor"].max() + 1) if not data_frame.empty else 1001
    registro = {
        "id_proveedor": nuevo_id,
        "nombre": nombre.strip() if nombre else "",
        "telefono": telefono.strip() if telefono else None,
        "email": email.strip().lower() if email else None,
        "cantidad_productos": 0,
        "puede_eliminar": True
    }
    nuevo_df = pd.DataFrame([registro])
    return pd.concat([data_frame, nuevo_df], ignore_index=True)


def editar_proveedor(data_frame, id_proveedor, cambios):
    indice = data_frame.index[data_frame["id_proveedor"] == id_proveedor]
    if len(indice) == 0:
        return data_frame
    for campo, valor in cambios.items():
        if campo in data_frame.columns:
            data_frame.at[indice[0], campo] = valor
    return data_frame


def eliminar_proveedor(data_frame, id_proveedor):
    proveedor = data_frame[data_frame["id_proveedor"] == id_proveedor]
    if proveedor.empty:
        return data_frame
    if int(proveedor.iloc[0]["cantidad_productos"]) != 0:
        print(f"No se puede eliminar el proveedor {id_proveedor}: tiene productos asociados.")
        return data_frame
    return data_frame[data_frame["id_proveedor"] != id_proveedor]


def buscar_proveedor(data_frame, termino):
    return data_frame[data_frame["nombre"].str.contains(termino, case=False, na=False)]


def main():
    proveedores = generar_proveedores(10)
    proveedores_df = pd.DataFrame(proveedores)
    proveedores_limpios = limpiar_proveedores(proveedores_df)

    print("--- Proveedores generados ---")
    print(proveedores_limpios)

    print("\n--- Registrar nuevo proveedor ---")
    proveedores_limpios = crear_proveedor(proveedores_limpios, "Proveedor Nuevo", "3123456789", "nuevo@proveedor.com")
    print(proveedores_limpios.tail(1))

    print("\n--- Buscar proveedores por nombre 'Proveedor' ---")
    encontrados = buscar_proveedor(proveedores_limpios, "Proveedor")
    print(encontrados[["id_proveedor", "nombre", "telefono", "email"]])

    print("\n--- Editar proveedor ---")
    proveedores_limpios = editar_proveedor(proveedores_limpios, 1001, {"telefono": "3200000000", "email": "actualizado@proveedor.com"})
    print(proveedores_limpios[proveedores_limpios["id_proveedor"] == 1001])

    print("\n--- Eliminar proveedor si no tiene productos asociados ---")
    proveedores_limpios = eliminar_proveedor(proveedores_limpios, proveedores_limpios.iloc[0]["id_proveedor"])
    print(proveedores_limpios)


if __name__ == "__main__":
    main()

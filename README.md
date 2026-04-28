# NT_20261_TrackStock

Simulación de gestión de proveedores para módulo de inventarios.

Este proyecto genera proveedores sintéticos, aplica reglas de limpieza de datos y simula operaciones básicas como:
- creación de proveedor
- edición de datos
- eliminación condicionada (solo si no tiene productos asociados)
- búsqueda por nombre

La implementación actual se centra en el nuevo módulo de proveedores definido por las historias de usuario.

## Instrucciones

1. Instala dependencias:
   ```bash
   pip install -r requirements.txt
   ```
2. Ejecuta la simulación:
   ```bash
   python main.py
   ```

## Estructura de archivos

- `main.py`: script principal que ejecuta la simulación.
- `utils/HU_proveedoresSimulacion.py`: genera proveedores sintéticos.
- `utils/HU3_limpiezaProveedores.py`: limpia y valida la información de proveedores.
- `requirements.txt`: dependencias necesarias.

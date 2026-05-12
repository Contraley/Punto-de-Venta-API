# API Punto de Venta

API REST para un sistema de punto de venta desarrollada con Python (Flask) y MySQL.

## Tecnologías utilizadas

- **Python 3** con Flask (framework web)
- **MySQL** como base de datos
- **flask-jwt-extended** para autenticación con tokens JWT
- **mysql-connector-python** para la conexión a MySQL
- **flask-mysqldb** para integración de MySQL con Flask
- **BLOB** para almacenar imágenes en la base de datos

## Estructura del proyecto

```
API Punto de Venta/
├── SQL/
│   └── api_db.sql              ← Script de la base de datos
├── app.py                      ← Archivo principal (arranca el servidor)
├── config.py                   ← Configuración (BD y clave JWT)
├── db.py                       ← Conexión a MySQL
├── controllers/                ← Capa de RUTAS (endpoints)
│   ├── usuario_controller.py
│   ├── auth_controller.py
│   ├── producto_controller.py
│   └── venta_controller.py
├── services/                   ← Capa de LÓGICA DE NEGOCIO
│   ├── usuario_service.py
│   ├── auth_service.py
│   ├── producto_service.py
│   └── venta_service.py
├── repositories/               ← Capa de ACCESO A DATOS
│   ├── usuario_repository.py
│   ├── producto_repository.py
│   └── venta_repository.py
├── models/                     ← Capa de MODELOS
│   ├── usuario.py
│   ├── producto.py
│   └── venta.py
├── requirements.txt            ← Dependencias
└── Documentacion.md            ← Este archivo
```

### ¿Qué hace cada capa?

| Capa | Carpeta | ¿Qué hace? |
|------|---------|-------------|
| Controllers | `controllers/` | Recibe las peticiones HTTP y regresa respuestas JSON |
| Services | `services/` | Valida los datos y aplica las reglas de negocio |
| Repositories | `repositories/` | Ejecuta las consultas y procedimientos almacenados en la BD |
| Models | `models/` | Clases que representan las entidades (Usuario, Producto, Venta) |

## Instalación y ejecución

### 1. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### 2. Crear la base de datos

Abrir **MySQL Workbench** y ejecutar el archivo `SQL/api_db.sql` completo.

### 3. Configurar la conexión

En `config.py`, verificar los datos de conexión:
```python
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "tu_password",
    "database": "DBPUNTOVENTA"
}
```

### 4. Ejecutar la API

```bash
python app.py
```

- Servidor: **http://localhost:5000**

---

## Autenticación con JWT (Token)

### Flujo general

1. El cliente llama al endpoint de login (`POST /auth/login`) enviando correo y contraseña.
2. La API valida las credenciales en la tabla `Usuarios`.
3. Si son correctas, la API genera un **token JWT** y lo regresa al cliente.
4. En las siguientes llamadas, el cliente envía el token en el header:
   - `Authorization: Bearer <token>`
5. Los endpoints protegidos verifican el token antes de responder.

### Respuestas del token

Si el token es válido, el endpoint responde normalmente.

Si el token no está o es incorrecto:
```json
{"msg": "Missing Authorization Header"}
```

Si el token ya expiró:
```json
{"msg": "Token has expired"}
```

---

## Códigos de estado HTTP

| Código | Significado |
|--------|-------------|
| 200 | OK |
| 201 | Creado |
| 400 | Petición incorrecta |
| 401 | No autorizado |
| 404 | No encontrado |
| 409 | Conflicto |
| 422 | Datos inválidos |
| 500 | Error del servidor |

---

## Endpoints

### Usuarios

| Método | Ruta | Descripción | Token |
|--------|------|-------------|-------|
| POST | `/api/usuarios` | Registrar usuario | No |
| GET | `/api/usuarios/<id>` | Obtener usuario | Sí |

### Autenticación

| Método | Ruta | Descripción | Token |
|--------|------|-------------|-------|
| POST | `/auth/login` | Iniciar sesión | No |

### Productos

| Método | Ruta | Descripción | Token |
|--------|------|-------------|-------|
| POST | `/api/productos` | Registrar producto | Sí |
| PUT | `/api/productos/<id>` | Modificar producto | Sí |
| GET | `/api/productos` | Listar productos | Sí |
| GET | `/api/productos/<id>` | Obtener un producto | Sí |

### Ventas

| Método | Ruta | Descripción | Token |
|--------|------|-------------|-------|
| POST | `/api/ventas` | Registrar venta | Sí |
| GET | `/api/ventas/reporte/caja` | Reporte por caja | Sí |
| GET | `/api/ventas/reporte/producto` | Reporte por producto | Sí |

---

## Ejemplos de peticiones (Postman)

### 1. Registrar un usuario

**POST** `http://localhost:5000/api/usuarios`

```json
{
    "nombre": "Milton",
    "apellido": "Perez",
    "correo": "milton@correo.com",
    "contrasena": "Password1",
    "telefono": "6141234567",
    "direccion": "Calle Falsa 123",
    "imagen": "<imagen en base64>",
    "alias": "miltonp",
    "fecha_nacimiento": "15-05-2000"
}
```

| Respuesta | Código | JSON |
|-----------|--------|------|
| Éxito | 201 | `{"mensaje": "Usuario registrado correctamente."}` |
| Ya existe | 409 | `{"error": "El usuario ya esta registrado."}` |
| Datos mal | 422 | `{"error": "La contrasena debe tener minimo 8 caracteres."}` |

### 2. Iniciar sesión (obtener token)

**POST** `http://localhost:5000/auth/login`

Body → raw → JSON:
```json
{
    "correo": "milton@correo.com",
    "contrasena": "Password1"
}
```

Respuesta exitosa:
```json
{
    "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6..."
}
```

### 3. Usar el token en endpoints protegidos

En Postman, ir a la pestaña **Authorization** → seleccionar **Bearer Token** → pegar el `access_token`.

O manualmente en **Headers**:
- `Authorization`: `Bearer <tu_token_aquí>`
- `Content-Type`: `application/json`

**Muy importante** → el header debe empezar con `Bearer` seguido de un espacio y luego el token.

### 4. Registrar un producto (con token)

**POST** `http://localhost:5000/api/productos`

**Header:** `Authorization: Bearer <tu_token>`

```json
{
    "codigo": "PROD-001",
    "descripcion": "Coca-Cola 600ml",
    "precio": 18.50,
    "existencias": 100,
    "estatus": 1,
    "unidades": "pieza",
    "imagen": "<imagen en base64>"
}
```

| Respuesta | Código | JSON |
|-----------|--------|------|
| Éxito | 201 | `{"mensaje": "Producto registrado."}` |
| Ya existe | 409 | `{"error": "El producto ya existe."}` |
| Datos mal | 422 | `{"error": "El campo 'codigo' es obligatorio."}` |
| Sin token | 401 | `{"msg": "Missing Authorization Header"}` |

### 5. Modificar un producto

**PUT** `http://localhost:5000/api/productos/1`

**Header:** `Authorization: Bearer <tu_token>`

```json
{
    "precio": 20.00,
    "existencias": 150
}
```

| Respuesta | Código | JSON |
|-----------|--------|------|
| Éxito | 200 | `{"mensaje": "Producto actualizado correctamente."}` |
| No existe | 404 | `{"error": "Producto no encontrado."}` |

### 6. Registrar una venta

**POST** `http://localhost:5000/api/ventas`

**Header:** `Authorization: Bearer <tu_token>`

```json
{
    "numero_caja": 1,
    "productos": [
        {"producto_id": 1, "cantidad": 3},
        {"producto_id": 2, "cantidad": 1}
    ]
}
```

| Respuesta | Código | JSON |
|-----------|--------|------|
| Éxito | 201 | `{"mensaje": "Venta registrada.", "folio": "TK-00001", "total": 75.50}` |
| Sin stock | 400 | `{"error": "Existencias insuficientes para el producto."}` |
| Datos mal | 422 | `{"error": "Debe incluir al menos un producto."}` |

### 7. Reporte por caja

**GET** `http://localhost:5000/api/ventas/reporte/caja?caja=1&fecha_inicio=01-01-2026&fecha_fin=31-12-2026`

**Header:** `Authorization: Bearer <tu_token>`

| Respuesta | Código | JSON |
|-----------|--------|------|
| Éxito | 200 | `[{"numero_caja": 1, "codigo_producto": "PROD-001", ...}]` |
| Sin datos | 404 | `{"error": "No se encontraron registros."}` |

### 8. Reporte por producto

**GET** `http://localhost:5000/api/ventas/reporte/producto?producto_id=1&fecha_inicio=01-01-2026&fecha_fin=31-12-2026`

**Header:** `Authorization: Bearer <tu_token>`

---

## Seguridad

- Las contraseñas se encriptan con **SHA-256** antes de guardarse.
- Se usa **flask-jwt-extended** para generar y verificar tokens JWT.
- Las rutas protegidas requieren el header: `Authorization: Bearer <token>`

## Imágenes

- Se envían como string en **base64** en el JSON.
- Se convierten a **bytes** y se guardan en columnas tipo **LONGBLOB**.
- Al consultar, se convierten de vuelta a base64 para regresarlas en JSON.

## Base de datos

- **Procedimientos almacenados** para operaciones de INSERT y UPDATE.
- **Vistas** para los reportes de ventas (por caja y por producto).
- **Funciones** para calcular importes y generar folios.

# Portal-de-reclamos

Este repositorio ahora contiene una demo web simple de **Sudoku 4x4 con login**.

## Funcionalidades

- Login básico del lado cliente.
- Sudoku 4x4 fácil para empezar rápido.
- Botón para verificar si la solución es correcta.
- Reinicio del tablero y cierre de sesión.
- Interfaz visual moderna y responsiva para desktop/móvil.
- Animación de confeti al resolver el Sudoku correctamente.

> Credenciales demo: `admin` / `1234`

## Ejecutar en local

Como es una app estática (HTML/CSS/JS), puedes correrla con cualquier servidor web simple.

```bash
python3 -m http.server 8000
```

Luego abre `http://localhost:8000`.

## Subirla a una página (opción rápida)

Puedes publicarla fácilmente en **GitHub Pages**:

1. Sube estos archivos a tu repositorio en GitHub.
2. Ve a **Settings > Pages**.
3. En **Build and deployment**, selecciona:
   - **Source:** Deploy from a branch
   - **Branch:** `main` (root)
4. Guarda los cambios.
5. GitHub te dará una URL pública para acceder al Sudoku.

# El Poder de los Nueve

Programa de consola inspirado en *Attack on Titan*. Permite asignar un portador a cada uno de los Nueve Titanes, registrar sus notas de batalla (1 a 10) y ver su promedio. Si el promedio es 6.0 o más, el portador aprueba.

## Archivos

- `main.py`: menú principal con ciclo `while`.
- `funciones.py`: los titanes, el registro de notas y el promedio.
- `dibujo.py`: dibujo de despedida a color con colorama.
- `prueba_entorno.py`: verifica las librerías del entorno virtual.
- `requirements.txt`: dependencias.

## Cómo ejecutarlo

```bash
python -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements.txt
python main.py
```

## Ramas

- `main`: versión estable.
- `develop` / `dev`: integración.
- `feature/...`: una rama por funcionalidad, por ejemplo `feature/aprueba`.

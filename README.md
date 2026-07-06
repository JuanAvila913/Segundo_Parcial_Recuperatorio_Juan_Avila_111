# MEDICPY — Sistema de Gestión de Guardia Médica

Sistema de consola para registrar pacientes en una guardia médica, con login de médicos, estadísticas y recomendaciones automáticas.

## Dependencias

```
pip install colorama
```

## Cómo ejecutar

```
python main.py
```

## Módulos

- `main.py` — Punto de entrada y menú principal
- `pacientes.py` — Alta, modificación y búsqueda de pacientes
- `clinica.py` — Evaluación de condiciones y reglas
- `reglas.py` — Reglas data-driven para recomendaciones
- `estadisticas.py` — Cálculos de máximos, mínimos y promedios
- `persistencia.py` — Lectura y escritura en `clinica.json`
- `usuarios.py` — Login, registro y administración de médicos
- `validaciones.py` — Funciones de validación de entradas
- `interfaz.py` — Menús, fichas y gráficos en consola

## Archivos de datos

- `clinica.json` — Pacientes y estadísticas (se genera al ejecutar)
- `usuarios.json` — Usuarios registrados
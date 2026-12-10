# Evaluación Cálculo Numérico - Sistema frontal de junio 2023 en el Maule

Hugo Albornoz Contreras - Computación Numérica S2

Entre el 22 y el 26 de junio de 2023 un sistema frontal dejó intensas lluvias en el Maule y en Constitución, haciendo una evacuación de 1800 personas por la crecida del río. En el desarrollo del trabajo, se analizan dos registros de este evento, a través de cálculo numérico.

- lluvia_talca.csv trae la lluvia acumulada en Talca en milímetros (P_mm), medida cada 3 horas desde las 00:00 del 22 de junio (t_h, de 0 a 96), con un dato faltante en t = 48 h por una falla del sensor.

- caudal_maule.csv trae el caudal medio diario del río Maule cerca de Constitución en m³/s (Q_m3s), con su fecha y los días transcurridos desde el 22 de junio (t_dias, de −7 a 23).

Los dos archivos se leen desde Python como listas de listas y, en cada pregunta, se seleccionan solo los nodos necesarios. Con los datos de lluvia se reconstruye el valor perdido usando interpolación de Newton y se calcula la intensidad de la lluvia con derivadas numéricas. Con los de caudal se ajusta un polinomio por Vandermonde y Lagrange para ubicar el peak de la crecida, se deriva para ver qué tan rápido subió y bajó el río, y se integra con las reglas de Newton-Cotes para obtener el volumen de agua evacuado. Por último, se calcula el volumen de lluvia sobre Talca y se comparan los resultados.

## Requisitos

* Python 3.x (verificar con `python --version` o `py --version`).
* Instalar dependencias: [requirements.txt](https://github.com/Hugo0AC/computacionnumerica_lab4_hugoalbornoz/blob/main/requirements.txt). Solo se usa NumPy, y únicamente para verificar los resultados.

## Cómo ejecutar

1. Clonar el repositorio en la carpeta deseada: `git clone https://github.com/Hugo0AC/computacionnumerica_lab4_hugoalbornoz.git`
2. Entrar en la carpeta del proyecto: `cd computacionnumerica_lab4_hugoalbornoz`
3. Verificar si Python está instalado: `python --version` o `py --version`
4. Crear el entorno virtual: `python -m venv .venv`
5. Activar el entorno virtual: `.\.venv\Scripts\Activate.ps1`
   1. Si falla por restricciones de ejecución, escribir primero: `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` y volver a activar el entorno.
6. Instalar dependencias: `python -m pip install -r requirements.txt`
7. Ejecutar cada script, uno por pregunta:

| Pregunta | Comando |
|---|---|
| P1: Interpolación de Newton | `python .\src\p1_newton.py` |
| P2: Vandermonde y Lagrange | `python .\src\p2_vandermonde_lagrange.py` |
| P3: Diferenciación numérica | `python .\src\p3_derivacion.py` |
| P4: Integración de Newton-Cotes | `python .\src\p4_integracion.py` |
| P5: Volúmenes y análisis crítico | `python .\src\p5_volumenes.py` |

## Estructura de carpetas

```
computacionnumerica_lab4_hugoalbornoz/
├── data/                   # entrada: lluvia_talca.csv (Tabla 1) y caudal_maule.csv (Tabla 2)
├── src/                    # código: p1_newton.py, p2_vandermonde_lagrange.py, p3_derivacion.py, p4_integracion.py, p5_volumenes.py, obtener_datos.py
├── results/                # tablas y gráficos generados
├── .gitignore
├── informe.md
├── README.md
└── requirements.txt
```
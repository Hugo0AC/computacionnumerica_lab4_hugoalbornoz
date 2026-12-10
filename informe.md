# Pregunta 1 - Recuperar el dato perdido

## 2. Fórmula y estimación de P(48)

t = 48 está a 9 h de x₀ = 39 y a 6 h de x₄ = 54, por lo que está más cerca del final y corresponde la fórmula regresiva (Newton hacia atrás). El resultado es P(48) ≈ 82,9100 mm. No cambiaría con la otra fórmula, porque por 5 nodos pasa un único polinomio de grado ≤ 4 y ambas son formas distintas de escribirlo (en el código la diferencia es 0,0).

## 3. Estimación del error

Con el nodo t = 57 se obtiene un error estimado de +0,5000 mm, es decir, el valor real debería ser algo mayor que la estimación.

## 4. Comparación con el dato real

El error absoluto es 0,5100 mm (0,6189 %), así que la estimación es buena. En magnitud el error estimado (0,5000 mm) es casi igual al real (0,5100 mm), pero el signo es opuesto: el real fue negativo (−0,5100 mm), o sea, el polinomio sobreestimó la lluvia. La hipótesis que no se cumple del todo es que la derivada de orden 5 sea suave y casi constante: la lluvia crece de forma irregular y los datos son de un modelo (ERA5), no de una estación.



# Pregunta 2 - Peak de la crecida

## 2. Verificación en t = 2,5

Ambas formas dan el mismo valor (5758,8619 m³/s), porque por 4 nodos pasa un único polinomio de grado ≤ 3 y Lagrange y Vandermonde son dos formas de escribirlo.

## 3. Peak con grado 3

P₃′(t) = 0 da dos raíces: t ≈ −0,7755 y t ≈ 2,4419. Se elige t* = 2,4419 días, porque la otra cae antes del temporal, fuera del rango de los datos, y corresponde a un mínimo. Como t = 2 es el 24 de junio a las 00:00, el peak ocurrió el 24 de junio hacia las 10:30 (0,4419 · 24 h ≈ 10,6 h), con un caudal de 5764,30 m³/s.

## 4. Peak con grado 2

El peak con grado 2 es t* = 2,3828 días (24 de junio hacia las 09:10) con 5651,00 m³/s. Difiere del de grado 3 en 1,4 h y 113,30 m³/s (≈ 2 %), por lo que ambos son consistentes. En los dos casos es interpolación, porque t* queda dentro del intervalo de los nodos ([0, 3] y [1, 3]). El caudal máximo es mayor que cualquier dato de la tabla (5481,77 m³/s), lo que muestra que el peak real ocurrió entre las mediciones diarias.



# Pregunta 3 - Tasas de variación

## 1. Intensidad de la lluvia

La lluvia fue más intensa en t = 78 h (25 de junio a las 06:00), con 4,5000 mm/h.

## 3. Volumen sobre Talca

La mayor intensidad (4,5000 mm/h) equivale a 4,5 × 10⁻³ m/h × 232 × 10⁶ m² = 1.044.000 m³/h de agua cayendo sobre la comuna.

## 4. Variación del caudal

El río subió más rápido el 23 de junio (t = 1, +2204,3900 (m³/s)/día) y bajó más rápido el 26 de junio (t = 4, −1398,2450 (m³/s)/día). Q′ cambia de signo entre el día 2 y el día 3, es decir, entre el 24 y el 25 de junio. Esto es coherente con el peak de la P2 (t* ≈ 2,44 días): el caudal sube mientras Q′ > 0 y baja cuando Q′ < 0, así que el máximo está donde Q′ pasa por cero.



# Pregunta 4 - Volumen evacuado por el Maule

## 5. Exceso respecto a Colbún

Al volumen de Simpson 1/3 (2666,1292 Mm³) se le resta el volumen sin temporal (278,0179 Mm³) y queda un exceso de 2388,1113 Mm³. Esto equivale a 154,6704 % de la capacidad del embalse Colbún (1.544 Mm³), es decir, el río evacuó casi 1,5 veces el volumen de ese embalse solo por encima de su caudal normal.



# Pregunta 5 - Volúmenes llovidos y análisis crítico

## 3. P(96) − P(0) como integral

Como i(t) = P′(t), P es una antiderivada de i, y por el Teorema Fundamental del Cálculo la integral de i(t) entre 0 y 96 h es P(96) − P(0) = 155,8 mm. Es la misma idea de las otras preguntas: en la P3 se deriva P para obtener la intensidad, y en la P4 se integra el caudal Q para obtener el volumen, que son operaciones inversas.

## 4. Volumen más confiable

Me parece más confiable Simpson 1/3 (2666,1292 Mm³). Su error es de orden h⁴, mejor que el del trapecio (h²), que subestima en el peak de la crecida, donde la curva es muy marcada. Newton-Cotes de n = 4 tiene un orden mayor (h⁶), pero supone una función suave y el caudal cambia bruscamente entre días, por eso no mejora el resultado. Además, la Tabla 2 son promedios diarios modelados, no mediciones instantáneas, y ese error de los datos es mayor que la diferencia entre las reglas (menos de 0,6 %).



## Declaración de uso de IA

Se utilizó IA en este laboratorio: para transformar la salida de los scripts a archivos Markdown, para entender las fórmulas de las diferencias divididas y de Vandermonde, y como apoyo general en el código, las explicaciones y la redacción del informe. Los incisos de cada pregunta que no aparecen desarrollados en este informe, porque su respuesta está en los resultados del código, se encuentran en `results/Respuesta_p1.md` a `results/Respuesta_p5.md` (según la pregunta).

## Prompts utilizados

| N° | Pregunta e inciso | Herramienta y modelo | Prompt (textual) | Qué usó de la respuesta | Cómo lo verificó |
|---|---|---|---|---|---|
| 1 | P1 a P5 (salida de resultados) | ChatGPT | "Te entregaré cinco códigos en Python, cada uno con una función main() que contiene datos de funciones y varios print(). Transforma esos print() en salidas a archivo Markdown (.md) dentro de la ruta relativa results\, con nombres Respuesta_p1 hasta Respuesta_p5 (en orden de entrega) y con cada resultado claramente rotulado, usando tablas cuando corresponda. El texto de salida debe estar en español, sin tildes ni eñes. No modifiques nada del código original: ajusta únicamente las salidas." | Las salidas a archivos .md | Se comprobó que los .md mostraran los mismos valores que el código |
| 2 | P1.1 | Gemini | "Muéstrame, paso a paso, las fórmulas necesarias para calcular una tabla de diferencias divididas mediante un proceso iterativo: cómo se inicializa la primera columna con los valores de la función y cómo se obtiene cada orden a partir del anterior usando los nodos" | La fórmula recursiva de las diferencias divididas | Se calculó a mano f[45,51] = 12,2/6 y se comparó con la tabla |
| 3 | P2.1 | Gemini | "Explicame, paso a paso, las fórmulas necesarias, a traves de un pseudocodigo sencillo, para resolver un sistema de ecuaciones mediante una matriz de Vandermonde mediante un proceso iterativo." | El pseudocódigo para resolver el sistema | Se comparó con Lagrange en t = 2,5 (ambos dan 5758,8619) |
| 4 | P1 a P5 (apoyo general) | Claude (Anthropic), Sonnet 5.5 | Conversación completa de apoyo con múltiples consultas sobre código, fórmulas y redacción | Funciones de integración (P4), corrección de errores del código (P2) y textos del informe y del README | Se contrastó con los resultados de `results/` y con NumPy |
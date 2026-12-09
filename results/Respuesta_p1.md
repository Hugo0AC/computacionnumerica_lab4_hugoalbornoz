# Respuesta Problema 1 - Recuperar el dato perdido (Interpolacion de Newton)

## 1. Tabla de diferencias divididas

Nodos utilizados (horas): 39, 42, 45, 51, 54

| Nodo | t (horas) | Orden 0 | Orden 1 | Orden 2 | Orden 3 | Orden 4 |
|---|---|---|---|---|---|---|
| 1 | 39.0 | 74.4 | 0.8999999999999962 | -0.07777777777777652 | 0.021296296296296136 | -0.0023868312757201484 |
| 2 | 42.0 | 77.1 | 0.4333333333333371 | 0.17777777777777715 | -0.014506172839506093 | 0.0 |
| 3 | 45.0 | 78.4 | 2.0333333333333314 | 0.003703703703704036 | 0.0 | 0.0 |
| 4 | 51.0 | 90.6 | 2.0666666666666678 | 0.0 | 0.0 | 0.0 |
| 5 | 54.0 | 96.8 | 0.0 | 0.0 | 0.0 | 0.0 |

## 2. Interpolacion de Newton en x = 48 horas

- **Newton hacia adelante:** 82.91000000000001
- **Newton hacia atras:** 82.91000000000001
- **Diferencia (adelante - atras):** 0.0

## 3. Estimacion del error

Nodos utilizados (horas): 39, 42, 45, 51, 54, 57

- **Error estimado (diferencia dividida de orden 5 por producto):** 0.49999999999999634

## 4. Analisis de errores

Se utiliza el valor obtenido con Newton hacia atras.

| Medida | Valor |
|---|---|
| Error absoluto | 0.5100 mm |
| Error relativo | 0.006189 |
| Error relativo porcentual | 0.6189% |
| Error real con signo | -0.5100 mm |
| Error estimado | 0.5000 mm |

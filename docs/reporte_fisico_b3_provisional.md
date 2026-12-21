# Reporte físico B3 (PROVISIONAL): soporte de umbrales y regímenes

**Fecha:** 21 de diciembre de 2026 (UTC−6). **Productos:** `codigo/04_diagnostico_fisico_b3.ipynb`,
`resultados/fisica_b3/provisional/`. Contrato y convenciones: `docs/fisica_b3_agregacion.md`.

> ⚠️ **Provisional.** Los intervalos salen del calendario XNYS de `exchange_calendars` 4.13.1,
> no de la base financiera validada (no consideran suspensiones individuales ni huecos de
> precios). No es la muestra definitiva, no fija umbrales y no sustituye la validación
> financiera. Las cifras son conteos de la muestra completa, no estimaciones; las
> observaciones no son independientes.

## 1. Cobertura y sincronización

- 47 230 intervalos empresa–sesión en 7 187 intervalos únicos (1998-01-05 a 2026-07-31). El
  conteo por empresa coincide con `pares_consecutivos_potenciales_b3` del inventario.
- Todos los intervalos son contiguos dentro de su empresa (sin huecos ni solapamientos) y el
  cierre UTC cae en la misma fecha que la sesión local.
- Ningún intervalo tiene problemas de cobertura: 0 horas parciales y 0 faltantes de Dst o AE
  (`tabla_b3p_01`). Por empresa, de 33 984 (RTX) a 250 487 (tramos largos) horas completas.
- Duraciones: 5 604 de 24 h, 1 559 de más de 24 h (fines de semana y festivos; máximo 168 h, la
  semana del 11 de septiembre de 2001) y 24 de menos de 24 h, en los tramos largos.
- Calidad: en los tramos largos, 1 400 intervalos tienen Dst provisional y AE *quick look* en su
  extremo; en RTX y EXC, todos. Un intervalo mezcla versiones (cruce 2020/2021).

## 2. Intensidades (intervalos únicos, `tabla_b3p_03`)

| | p50 | p95 | p99 | máximo | > umbral bajo | > propuesto | > umbral alto |
|---|---|---|---|---|---|---|---|
| X_D = −mín Dst (nT) | 21 | 74 | 139 | 422 | 892 (50) | 174 (100) | 27 (200) |
| X_A = máx AE (nT) | 458 | 1 090.7 | 1 429.28 | 2 597 | 3 253 (500) | 558 (1000) | 58 (1500) |

Hay valores exactamente iguales al umbral (por ejemplo, 6 intervalos con X_D = 100 y 4 con
X_A = 1000); según la ficha quedan inactivos.

## 3. Regímenes en las nueve combinaciones (intervalos únicos, `tabla_b3p_04`)

| c_D \ c_A | 500 | 1000 | 1500 |
|---|---|---|---|
| **50** | solo D 30 · solo A 2 391 · ambos 862 | 483 · 149 · 409 | 839 · 5 · 53 |
| **100** | 3 · 3 082 · 171 | **44 · 428 · 130** (propuesta) | 134 · 18 · 40 |
| **200** | 0 · 3 226 · 27 | 2 · 533 · 25 | 10 · 41 · 17 |

Con los umbrales propuestos, 6 585 de 7 187 intervalos quedan en «ninguno». RTX tiene 8 «solo
Dst», 72 «solo AE» y 27 «ambos»; EXC tiene 8, 87 y 27. Con c_D = 200, RTX y EXC tienen 0 «solo
Dst» con AE 500 o 1000.

## 4. Bloques, concentración y correlación

- **Bloques (tolerancia 0, `tabla_b3p_06`):** Dst > 100 forma 120 bloques (79 de un solo
  intervalo); AE > 1000, 422 bloques (319 de uno). Dst > 200: 23 bloques. En RTX y EXC, Dst > 100
  da 26 bloques y Dst > 200, 6. Con tolerancia 1, Dst > 100 pasa a 118 bloques y AE > 1000 a 373.
- **Concentración (`tabla_b3p_05`, `tabla_b3p_06`):** con Dst > 200, los 5 intervalos con mayor
  Z_D concentran 46.0 % de la suma de Z_D y los 3 bloques mayores, 47 %. Con Dst > 100, 16.6 % y
  20 %; con AE > 1000, 5.5 % y 6 %. En RTX/EXC, con Dst > 100, los 3 bloques mayores suman 45.9 %.
- **Correlación (`tabla_b3p_08`):** Pearson X_D–X_A 0.702 y Spearman 0.742. Con los umbrales
  propuestos, Pearson Z_D–Z_A 0.502 (VIF de dos regresores 1.34; sin SPY) y 74.7 % de las
  activaciones de Dst ocurren con AE también activa. En RTX/EXC, Pearson Z_D–Z_A 0.633/0.617.

## 5. Episodios documentales (`tabla_b3p_10`, `tabla_b3p_11`)

- Los 19 episodios quedan representados en los intervalos bursátiles igual que en las ventanas
  documentales: Dst 19/18/17 y AE 19/19/14. Sus extremos bursátiles coinciden con los
  documentales en los 19.
- **EV-2022-02** (arrastre LEO; vinculado a GSAT e IRDM) es el único episodio que, con los
  umbrales propuestos, sólo queda representado por AE: X_D = 66 nT, X_A = 1 175 nT.
- Mecanismos en los vínculos: GNSS/ionosfera 15 episodios, MWD/declinación 13, GIC en redes 12,
  WAAS 5 y arrastre LEO 3. La representación por umbral **no** es prueba de daño ni de capacidad
  predictiva; la exposición de las empresas es potencial (tipo 2 o 3) salvo DE en Gannon (tipo 1).

## 6. Limitaciones

1. Calendario provisional: sin suspensiones individuales, huecos de precio ni recortes finales
   de la línea financiera. El cierre es el regular del calendario, no la hora del último precio.
2. Los intervalos largos (fines de semana, festivos) tienen más horas para contener un pico.
3. Dst provisional y AE *quick look* desde 2021: los tramos de RTX y EXC dependen sólo de ellos.
4. Bloques ≠ tormentas: la regla puede unir dos tormentas o partir una.
5. Correlación y VIF sin SPY: cota parcial de la colinealidad del modelo.
6. La lista de 19 episodios favorece tormentas severas; no describe la serie continua.

## 7. Propuestas metodológicas para discutir (redactadas con IA; deciden Marco y Luis)

1. Repetir este cuaderno con `FUENTE = "definitivo"` antes de cerrar umbrales y comparar
   `tabla_b3d_*` con `tabla_b3p_*`.
2. Revisar con especial cuidado RTX y EXC: con Dst > 100 tienen 35 intervalos activos en 26
   bloques y sólo 8 «solo Dst»; con Dst > 200, 6 bloques.
3. Antes de estimar, decidir y anotar: tratamiento de intervalos con NaN, regla de horas
   parciales (si los intervalos definitivos traen cierres fuera de la hora en punto) y la
   regla de bloques que se usará para describir la dependencia temporal.
4. Considerar en la interpretación que EV-2022-02 sólo aparece por AE con los umbrales propuestos.

## 8. Interpretación

[por llenar por Marco]

# Diagnóstico del ecosistema digital de Diego · BORRADOR D1

Versión 0.1 · 2026-12-13 · Claude · Estado: **borrador, faltan los datos de E09** (marcados ⟦E09⟧). No entregar aún.
Fuentes: Evidencias/02-15. Para Diego: español sencillo. Detalle técnico al final.

## 1. En una página
- Tienes **13 programas** propios. Casi todos sirven y se usan; ninguno sobra del todo. El problema no es que falten
  programas sino que varios hacen partes de lo mismo (ordenar carpetas, abrir enlaces) y que no todos tienen copia segura.
- Tu trabajo mensual (sin egresos) toma unas **3 a 6 horas**, más los picos de fin de año. Lo que más tiempo se lleva
  es **armar y cotejar el Excel de contratos nuevos** (SECOP contra la base de Neyla).
- El piloto de egresos funcionó: **de ≈1 hora a ≈30 minutos por tanda**, sin IA.
- Hay **un asunto con fecha**: antes del 1 de enero hay que corregir cómo el Prototipo pone el año a los egresos y
  preparar el libro 2027. Si no, desde enero los pagos de contratos 2026 quedarán con fecha equivocada.
- Tus datos están bien protegidos porque todo es local. Lo débil son las **copias de respaldo**: ningún programa tiene
  copia fuera del PC más allá del respaldo del 8 de diciembre ⟦E09: respaldo nuevo hecho sí/no⟧.

## 2. Tus programas (resumen de Evidencias/13)
| Qué hacer | Programas |
|---|---|
| Conservar como están | Centro Documental, NOMBRES (el central), PEGADOR, PORTERO, CAUCE, VIGÍA Avisos, Prototipo |
| Coordinar (se cruzan con otro) | GENERADOR, RUTAS, ENLACES |
| Evaluar (falta saber si lo usas) | MINUTARIO |
| Retirar del Centro, sin borrar | SECUENCIADOR |
| Enlazar | MIMI Context System con la memoria del proyecto |
Tu PC: ⟦E09: modelo, RAM, disco libre, Windows, Office⟧. Versiones vigentes y copias viejas que pueden abrirse por
error: ⟦E09 paso 2⟧.

## 3. Dónde se puede ganar tiempo (en orden)
1. Año de egresos y libro 2027 (**urgente, diciembre**). Encargo listo en borrador (E10).
2. Armar y cotejar el Excel de contratos nuevos: comparar SECOP y la base de Neyla automáticamente y mostrarte solo
   las diferencias. Tú decides qué dato vale.
3. Usar el método de NOMBRES también para contratos e informes (menos cambios de programa).
4. Respaldo automático después de cada versión nueva.
5. Señalar documentos con espacios de firma vacíos.
6. Minutas: primero ver qué hace ya MINUTARIO con tus minutas reales.
7. Comprimir PDF, leer actas de liquidación a fin de año, buscador de documentos.
**No se automatiza** (porque te gusta tu método o porque es decisión tuya): carga en SIA, marcado en SECOP, decidir
sobre firmas y sobre diferencias entre fuentes, casos excepcionales.

## 4. Riesgos principales
1. Fechas de egresos equivocadas desde enero (seguro si no se corrige).
2. Pérdida del disco sin respaldo reciente ⟦E09⟧.
3. Abrir una versión vieja de un programa (ya pasó una vez) ⟦E09 paso 2⟧.
4. Hacer muchos desarrollos a la vez. Regla: uno a la vez, cerrado con prueba real.

## 5. Lo que necesito que decidas (todo junto, en una tarjeta)
1. ¿Autorizas el encargo del año de egresos y el libro 2027 (E10)? Recomiendo sí, ya.
2. ¿Te sirve este orden de prioridades (sección 3)?
3. ¿Retiramos SECUENCIADOR del Centro, sin borrarlo?
4. ¿Reubicamos PORTERO a su propia carpeta? ¿Quieres copia del código en GitHub privado?
5. Dos datos: ¿usas MINUTARIO? ¿usas GENERADOR y RUTAS fuera de egresos?
6. Para E10: ¿la carpeta de 2027 será `Documentos\Contratos 2027`? ¿Cuál es la lista oficial de dependencias?

## 6. Qué sigue después de tu aprobación
- ChatGPT revisa este diagnóstico de forma independiente (encargo G4).
- Con tu visto bueno se cierra la etapa 1 y se pasa a la etapa 2 (diseño), un frente a la vez, empezando por E10.

---
## Anexo técnico (para Codex y revisores)
- Criterios de cierre de etapa 1: ver Checklist (6 de 11 al 2026-12-13; faltan inventario validado, Prototipo
  comprendido con [I] confirmados, alternativas documentales C1, informe aprobado).
- Evidencias: 10 procesos y línea base · 11 Prototipo · 12 G2 · 13 matriz · 14 seguridad · 15 prioridades.
- Hallazgo verificado hoy: `ProcesarEgresos` sigue en uso (40 registros, último 2026-12-12) aunque NOMBRES organiza
  los archivos; la hoja Egresos sigue creciendo (1.936 filas). Por eso la corrección del año es necesaria.

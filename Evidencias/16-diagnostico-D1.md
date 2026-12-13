# Diagnóstico del ecosistema digital de Diego · D1

Versión 1.1 · 2026-12-13 · Claude (arquitecto) · Estado: **revisado por Diego (respuestas D-14 a D-17); falta la revisión de ChatGPT (G4)**.
Cambios de la 1.1: E10 y E11 ya hechos (año de egresos corregido, libro 2027 listo, expedientes respaldados en disco de 1 TB).
Cierra la etapa 1 del Prompt maestro v0.4 cuando Diego lo apruebe (con revisión previa de ChatGPT, encargo G4 al final).
Fuentes: Evidencias/02 a 17 del repositorio `ecosistema-memoria`.

## 1. En una página
- **Tu equipo está bien** para todo lo que hacemos: ASUS Vivobook Go 15, Ryzen 5, 16 GB de RAM, Windows 11 Pro al día,
  Microsoft 365 de 64 bits y 256 GB libres. No hay que comprar nada. Todo el software que usamos es gratuito y libre.
- Tienes **13 programas propios**. Casi todos sirven y se usan. El problema no es que falten programas, sino que varios
  hacen partes de lo mismo (ordenar carpetas, abrir enlaces) y que algunos accesos abren versiones viejas.
- Tu trabajo mensual, sin contar egresos, toma unas **3 a 6 horas**, más los picos de fin de año. Lo que más tiempo se
  lleva es **armar y cotejar el Excel de contratos nuevos** (SECOP contra la base de Neyla).
- El piloto de egresos funcionó: **cada tanda pasó de ≈1 hora a ≈30 minutos**, sin IA.
- **Dos asuntos importantes:**
  1. **Año de egresos y libro 2027:** RESUELTO el 13-12 (E10). El libro 2026 ya pone bien el año en enero y el libro 2027
     está listo y vacío.
  2. **Respaldo:** RESUELTO el 13-12. Los programas tienen copia en Drive y los expedientes (25,9 GB) están en el disco
     externo de 1 TB, verificados archivo por archivo (E11). Se actualizan con doble clic, una vez por semana.

## 2. Tus programas
| Qué hacer | Programas | Por qué |
|---|---|---|
| Conservar como están | Centro Documental, NOMBRES (el central), PEGADOR, ENLACES, PORTERO, CAUCE, VIGÍA Avisos, Prototipo | Sirven y se usan |
| Conservar y evaluar a fondo después | MINUTARIO | Se usó en noviembre. Se revisa cuando lleguemos a las minutas |
| Coordinar | GENERADOR, RUTAS | NOMBRES ya hace su parte en egresos. Quedan para casos sueltos |
| Retirar del Centro, sin borrar | SECUENCIADOR | Tú mismo dijiste que puede desconfigurar el PC |
| Enlazar | MIMI Context System | Que no compita con la memoria del proyecto |

**Cómo abrir siempre la versión correcta:** usa el **Centro Documental anclado en la barra de tareas**, que abre la
versión vigente (NOMBRES 2.3.2). No uses el del **menú Inicio**, que está roto, ni el acceso que hay dentro de
`Documentos\Codex\2026-07-22`, que abre una versión de julio. Propongo que Codex los quite.

## 3. Dónde se puede ganar tiempo (en orden)
1. ~~Año de egresos y libro 2027~~ hecho (E10).
2. ~~Respaldo de expedientes~~ hecho (E11).
3. **Armar y cotejar el Excel de contratos nuevos**: comparar SECOP y la base de Neyla automáticamente y mostrarte solo
   las diferencias. Tú decides qué dato vale.
4. **El método de NOMBRES para contratos e informes**, para cambiar menos de programa.
5. **Señalar documentos con espacios de firma vacíos.**
6. **Minutas**: primero ver qué hace ya MINUTARIO con tus minutas reales. Necesitaré el manual de contratación de tu
   ESE y unas minutas de ejemplo.
7. Comprimir PDF, leer actas de liquidación a fin de año y un buscador de documentos.

**No se automatiza**, porque te gusta tu método o porque la decisión es tuya: la carga en SIA, el marcado en SECOP,
decidir sobre firmas y sobre diferencias entre fuentes, y los casos excepcionales.

Regla para todo lo anterior: **un desarrollo a la vez**, y no se pasa al siguiente sin una prueba real tuya.

## 4. Riesgos principales
| Riesgo | Qué tan grave | Qué hacer |
|---|---|---|
| Fechas de egresos equivocadas desde enero | Resuelto | E10 hecho; Diego corrige 2 filas viejas |
| Expedientes sin copia | Resuelto si se actualiza | Disco de 1 TB; actualizar cada semana y desconectarlo |
| Abrir una versión vieja de un programa (ya pasó una vez) | Medio | Usar el anclado y quitar los accesos viejos |
| Hacer muchos desarrollos a la vez | Medio | Uno a la vez |
| Subir por error datos de terceros a una IA o a internet | Alto, pero poco probable | Las reglas actuales ya lo impiden |

## 5. Lo que necesito que me respondas
1. **¿Autorizas E10, la corrección del año de egresos y el libro 2027?** Recomiendo sí, ya (te llega en una tarjeta aparte).
2. **¿Tienes otra copia de tus expedientes** (disco externo, servidor o carpeta de la clínica)? Si no, propongo un
   disco externo o más espacio en Drive. Decides tú, porque eso cuesta dinero.
3. ¿Te sirve el orden de la sección 3?
4. ¿Retiramos SECUENCIADOR del Centro, sin borrarlo, y quitamos los dos accesos viejos?
5. ¿Pasamos PORTERO a su propia carpeta (`Documentos\Codex\PORTERO`)?
6. ¿Usas GENERADOR y RUTAS para algo fuera de los egresos?
7. Para E10: ¿la carpeta de 2027 será `Documentos\Contratos 2027`? ¿Cuál es la lista oficial de dependencias (hoy está
   escrita de 10 maneras)?
8. Dos datos del Prototipo: ¿es normal que un RP aparezca en dos contratos (hay 4 casos)? ¿Te importa que algunos
   enlaces de SECOP sean de tipo "View" y otros "Update"?

Puedes responder todo en un solo mensaje, con el número de cada pregunta.

## 6. Qué sigue
- ChatGPT revisa este diagnóstico de forma independiente (bloque G4, abajo).
- Con tus respuestas y tu visto bueno se cierra la etapa 1 y empieza la etapa 2, con un frente a la vez, empezando por E10.

---
## Anexo técnico
- Criterios de cierre de la etapa 1: 8 de 11 (Checklist). Faltan 3, todos con respuesta tuya: inventario validado,
  significados del Prototipo confirmados (pregunta 8) y este informe aprobado.
- Evidencias: 10 procesos y línea base · 11 Prototipo · 12 G2 normas y minutas · 13 matriz · 14 seguridad y restauración ·
  15 prioridades y riesgos · 17 revisión de E09 (equipo, versiones, licencias, respaldo, datos).
- Verificado el 2026-12-13: `ProcesarEgresos` del Prototipo sigue en uso (40 registros, el último el 2026-12-12), y la
  hoja Egresos tiene 1.936 filas. Respaldo en `H:\Mi unidad\Respaldos-Codex\2026-12-13\` (2 ZIP con SHA-256 verificado).

## Encargo G4 para ChatGPT (pegar en el chat "Ayudante de Claude")
```
Actúa como revisor independiente y crítico. Te paso el diagnóstico que Claude (arquitecto del proyecto) preparó sobre
el ecosistema digital de un abogado que gestiona contratos de una ESE en Colombia, con programas propios hechos con IA
(Python/Tkinter, Excel con macros, .NET), todo local en Windows 11, sin servidor y sin compras.
Revisa:
1) ¿Las prioridades están bien ordenadas según tiempo ahorrado, riesgo y urgencia? ¿Falta alguna?
2) ¿Los riesgos están bien valorados? El respaldo de expedientes (≈26 GB) quedó en un disco externo de 1 TB que se
   actualiza con un .bat (robocopy sin borrar nada); los programas, en Google Drive. ¿Qué le falta a esa rutina
   (frecuencia, copia fuera de casa, ransomware) sin pagar servidores?
3) La corrección ya aplicada del año de egresos (año = fecha de proceso; si queda más de 7 días en el futuro, año
   anterior; si el mes es mayor que 12 o el día no existe, no registrar y avisar): ¿ves casos que falle?
4) ¿Algo de lo que se propone automatizar debería quedarse manual, o al revés?
5) ¿Qué preguntarías tú al usuario antes de cerrar la etapa?
Responde en español, en tablas cortas, diciendo qué verificaste y qué es opinión.
[PEGA AQUÍ, DEBAJO, TODO EL DIAGNÓSTICO DESDE "# Diagnóstico del ecosistema" HASTA "## Anexo técnico"]
```

# Encargo E14b para Codex · LIQUIDAR 1.0.1: el saldo cero sin leer siempre se confirma

Autor: Claude · 2026-12-14. Motivo: en la prueba E14, el acta 437-2026 dice «SALDO PENDIENTE POR EJECUTAR 2.100.000»
y el núcleo había propuesto 0 sin leerlo. Un saldo no leído ya no puede quedar LISTO.

## Instrucciones para Diego
1. Descomprime `entrada_liquidar_1.0.1.zip` en `Documentos\Codex\MIMI-OS\entrada_claude\` (reemplaza la carpeta
   `liquidar` si te pregunta).
2. Cierra el Centro. En Codex pega el bloque «ENCARGO E14b». Cuando termine, escribe «E14b listo».

```text
ENCARGO E14b · LIQUIDAR 1.0.1

1. Reemplaza en apps\liquidar el núcleo por entrada_claude\liquidar\liquidar\nucleo.py (versión 0.1.1) y agrega la
   prueba nueva de entrada_claude\liquidar\pruebas\test_liquidar.py (test_saldo_cero_sin_leer_nunca_queda_listo).
   No cambies nada más del núcleo.
2. Sube LIQUIDAR a 1.0.1 (título y tarjeta). En el visor, cuando la nota diga «Saldo no leído», pon el recorte del
   saldo primero y resalta la casilla del saldo en ámbar.
3. Borra el estado guardado de la prueba E14 (salidas\liquidar\*.json de confirmaciones; deja la caché de textos)
   para que Diego empiece limpio. No borres el Excel de prueba: renómbralo a «PRUEBA_E14_NO_USAR.xlsx».
4. Corre todas las pruebas de LIQUIDAR, compila el exe, publícalo en el Centro y ábrelo desde el anclado:
   comprueba que el 437-2026 queda CONFIRMAR con el saldo resaltado. Captura.
5. Commit en main «E14b: LIQUIDAR 1.0.1». Informe corto en ecosistema-informes\E14b\INFORME_E14b.md.

Al final del chat, en 3 líneas: versión 1.0.1 visible (sí/no), 437 en CONFIRMAR con saldo resaltado (sí/no),
pruebas y commit.
```

# Resolución — Ejercicio 3: Game jam

[Ver consigna](../../../consignas/industria/ej3.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Postmortem corto de referencia (jam de 48 h):**

* **Qué se pudo hacer:** personaje de 16×16 con 4 animaciones, un tileset de 20 tiles, 2 enemigos y la pantalla de título
* **Qué no:** el fondo con parallax y la animación de muerte del jefe
* **Decisiones que ahorraron tiempo:**
  * Paleta de 8 colores elegida en la primera hora: nunca hubo que decidir colores
  * Sprites de 16×16: cada frame tardaba minutos, no horas
  * Enemigos como palette swap uno del otro
* **Problemas al integrar:**
  * El motor filtraba las texturas: se arregló con *Nearest*
  * Pivotes en el centro: los personajes flotaban sobre el piso; se movieron a los pies
  * Escala no entera en la build web
* **Qué haría distinto:** definir la escala y el pivote con el programador en la primera hora; hacer el arte de lo que el jugador más ve (personaje y tiles) antes que la pantalla de título

## Cómo se llega

* Escribí el postmortem el mismo día que termina la jam, con capturas
* Separá lo que salió bien, lo que salió mal y por qué

## Errores frecuentes

* Postmortem que solo cuenta lo que se hizo
* Culpar al tiempo en lugar de analizar las decisiones

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Juego entregado con link | 3 |
| Qué se hizo y qué no, con causas | 3 |
| Decisiones que ahorraron tiempo | 2 |
| Aprendizajes aplicables a la próxima jam | 2 |

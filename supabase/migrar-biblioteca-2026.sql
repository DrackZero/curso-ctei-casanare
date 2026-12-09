-- Paso de la Biblioteca CTeI reconstruida (noviembre de 2026) a la base de datos.
-- Ejecutar UNA vez en Supabase → SQL Editor, DESPUÉS de publicar la rama biblioteca-ctei-2026 en main
-- y ANTES de cargar las respuestas nuevas desde el Editor de contenidos.
--
-- Qué hace:
--   1. Borra las respuestas correctas del banco anterior de los módulos 2 a 6 (10 por módulo).
--      Si se quedaran, el editor las mostraría marcadas sobre las preguntas nuevas, que son otras.
--      La tabla claves no tiene historial: las respuestas del banco anterior solo se conservan en
--      el archivo banco-preguntas-v2-CONFIDENCIAL.sql que tiene el equipo (no está en el repositorio).
--   2. Borra la versión del banco anterior guardada en la base, para que la plataforma use el
--      banco nuevo del repositorio (contenido/preguntas/m2.json a m6.json).
--      La versión borrada queda en el historial de contenido y se puede consultar.
--
-- Qué NO hace: no toca el módulo 1, ni cuentas, avance, intentos o constancias.
-- Después de ejecutarlo, las evaluaciones de los módulos 2 a 6 quedan sin respuestas: el servidor
-- responde «El módulo no tiene evaluación configurada» hasta que la coordinación marque en el
-- Editor de contenidos la respuesta correcta y la retroalimentación de cada pregunta y guarde.

begin;

delete from public.claves
 where modulo_id in ('m2', 'm3', 'm4', 'm5', 'm6');

delete from public.contenido
 where clave in ('preguntas:m2', 'preguntas:m3', 'preguntas:m4', 'preguntas:m5', 'preguntas:m6');

commit;

-- Comprobación: debe mostrar solo el módulo 1.
select modulo_id, count(*) as respuestas from public.claves group by modulo_id order by modulo_id;

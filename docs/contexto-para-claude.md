# Contexto para continuar el proyecto (traspaso)

Documento para que otra persona u otra sesión de Claude retome el trabajo sin perder lo decidido.
Estado al 10 de diciembre de 2026.

## 1. Situación actual

- La plataforma está **publicada y funcional**: https://drackzero.github.io/curso-ctei-casanare/
- Repositorio: https://github.com/DrackZero/curso-ctei-casanare. Las ramas `main` (lo publicado),
  `claude/security-users-setup-pc6per` y `biblioteca-ctei-2026` están en el mismo commit.
- Backend: Supabase, proyecto `csfcugfczltvwqmgwnro`, plan gratuito.
- **Contenido:** el de la «Biblioteca CTeI reconstruida» (noviembre de 2026), entregada por el
  equipo de CTeI. Cambió el orden de los módulos 2 a 6 frente a la versión de octubre.
- **Evaluaciones:** 6 preguntas por módulo (36 en total), todas presentadas en cada intento.
  Las respuestas las propuso el equipo de desarrollo el 10 de diciembre, por indicación de la
  ingeniera responsable, porque los solucionarios internos no llegaron. Están cargadas en la
  tabla `claves` y **pendientes de validación** por el equipo docente.
- **Sin participantes reales todavía:** 4 cuentas de prueba (2 de coordinación), 0 intentos.
- La versión anterior (octubre, con fichas WebP y guías PDF) quedó guardada fuera del repositorio,
  en la carpeta `Documents/curso-ctei-casanare-version-anterior` del equipo del practicante, y en
  el historial de Git (commit `0966fe7`).

## 2. Qué se construyó (en orden)

| Fecha | Cambio |
| --- | --- |
| 6 oct. | Migración del prototipo (localStorage, contraseñas en texto plano) a Supabase: Auth, RLS, calificación en el servidor, CSP, Ley 1581, recuperación de contraseña |
| 6 oct. | Validaciones de formularios, ajustes visuales del ingreso, reparación de cuentas sin perfil |
| 13 oct. | Modo prueba: la coordinación presenta evaluaciones sin que se guarden |
| 14 oct. | Editor de contenidos (preguntas, módulos, materiales, historial) y Supabase Storage |
| 16 oct. | Pantalla de carga |
| 20 oct. | Fichas WebP y banco v2: 10 preguntas por módulo, 8 al azar por intento (ya reemplazado) |
| 21 oct. | `es_admin()` en el esquema `privado`; `guardar_preguntas()` como SECURITY INVOKER |
| 27 oct. | Constancia de finalización con código y QR, y página pública de verificación |
| 23 nov. | Logo oficial GOV.CO en la cabecera y franja GOV.CO en el ingreso |
| 9 dic. | Biblioteca CTeI: módulos reordenados, una infografía por módulo, documentos de estudio descargables (Word; los del módulo 1 en PDF), panel «Materiales generales del curso» en el inicio, criterio de suficiencia del producto en cada módulo, vista de documentos Word en el editor y en la revisión de materiales |
| 9 dic. | Base de datos: se retiraron las respuestas y los bancos anteriores (`supabase/migrar-biblioteca-2026.sql`) |
| 10 dic. | 36 respuestas y retroalimentaciones cargadas en `claves`; el banco anterior del módulo 1 retirado de la base |

## 3. Cómo está organizado el contenido

| Qué | Dónde |
| --- | --- |
| Textos de los módulos (propósito, competencia, resultados, unidades, actividad, producto, `criterioProducto`, conexión) | `contenido/modulos.json` |
| Preguntas sin respuestas | `contenido/preguntas/m1.json` a `m6.json` |
| Inventario de materiales y su estado | `contenido/materiales.json` |
| Ruta formativa, producto final y materiales generales del inicio (`materialesGenerales`) | `contenido/curso.json` |
| Infografías | `assets/img/infografias/` (PNG horizontales, 2000 × 1210) |
| Documentos de estudio | `assets/docs/biblioteca/modulo-N/` y `assets/docs/biblioteca/general/` |

De dónde salió cada dato: título, horas y producto del archivo `00_LEER_PRIMERO`; resultados y
unidades de la ficha conceptual (01); propósito y competencia de la cartilla (02); actividad del
taller (05); conexión de la síntesis (08); preguntas del cuestionario (07). La evaluación en Word
(07), la guía para la plataforma, la matriz curricular y los solucionarios **no** se publican.

Ajustes editoriales hechos en la plataforma (no en los documentos): «CTEI» → «CTeI» en los textos
mostrados; errata «Afimar» → «Afirmar» (M4 · P6). En los metadatos de los Word se reemplazó el
nombre de quien los editó por «Equipo CTeI», porque el repositorio es público.

**Mientras exista una fila `preguntas:mX` en la tabla `contenido`, la plataforma la usa en lugar
del JSON del repositorio.** Hoy no hay ninguna: se usan los JSON.

## 4. Decisiones tomadas y por qué

- **Supabase en lugar de Django:** no hay servidor que mantener ni pagar; el esquema es SQL estándar.
- **Sin framework:** se publica en GitHub Pages sin compilar.
- **Repositorio público** (GitHub Pages gratis lo exige): las respuestas nunca se suben.
- **Rol como texto con CHECK:** está previsto un tercer rol, «tutor».
- **Publicar la biblioteca aunque estuviera incompleta** (decisión del practicante, 9 de diciembre).
- **Correo:** SMTP de Gmail con contraseña de aplicación. Pendiente: correo institucional.
- **Avisos del Security Advisor:** `presentar_evaluacion`, `emitir_constancia` y
  `verificar_constancia` son SECURITY DEFINER a propósito. «Leaked Password Protection» solo
  existe en el plan Pro; se compensa con contraseña mínima de 10 caracteres.

## 5. Datos y archivos confidenciales

| Qué | Dónde está |
| --- | --- |
| Respuestas correctas y retroalimentación | Supabase, tabla `claves` (solo la lee la coordinación) |
| `claves-biblioteca-2026-CONFIDENCIAL.sql` (respuestas vigentes) | Lo tiene el practicante, fuera del repositorio |
| `banco-preguntas-v2-CONFIDENCIAL.sql` (banco de octubre, reemplazado) | Lo tiene el practicante; obsoleto |
| Clave *secret* de Supabase | Solo en el panel de Supabase. Nunca en el repo ni en un chat |

Para exportar las respuestas desde Supabase (SQL Editor → Run → Export):

```sql
select modulo_id, orden, correcta, retroalimentacion from public.claves order by modulo_id, orden;
```

## 6. Cómo se trabaja con Supabase

- Los cambios de estructura van en `supabase/esquema.sql` (idempotente); el practicante lo ejecuta
  completo en **Supabase → SQL Editor → Run**.
- Desde una sesión de Claude con el conector de Supabase se pueden hacer consultas y cambios de
  datos (así se cargaron las respuestas). **Antes de borrar datos o cambiar algo grande, explicar
  al practicante qué hace y en qué orden, y esperar su visto bueno.**
- Crear cuentas siempre desde la plataforma. Rol de coordinación: `supabase/crear-admin.sql`.
- Configuración hecha: confirmación de correo, SMTP de Gmail, URL del sitio y Redirect URLs
  `https://drackzero.github.io/curso-ctei-casanare/**`.

## 7. Cómo probar sin tocar la base real

`pruebas/servidor_prueba.py` sirve una copia del sitio y responde como Supabase con una cuenta de
coordinación ficticia (tablas vacías, sin contenido guardado en la base):

1. Copiar los archivos del repositorio a una carpeta temporal y, en esa copia, cambiar en
   `js/config.js` `SUPABASE_URL` por `http://localhost:8765`.
2. `python pruebas/servidor_prueba.py <carpeta de la copia> 8765`
3. En el navegador, abrir `http://localhost:8765/404.html` y guardar en `localStorage` la clave
   `sb-localhost-auth-token` con una sesión falsa (JWT con `sub` = `00000000-0000-4000-8000-000000000001`
   y `exp` en el futuro). Después abrir `paginas/inicio.html`.

No sirve para probar la calificación (las funciones RPC responden error). Para eso se usa el
**modo prueba** de la coordinación en el sitio real.

Para revisar un Word generado se puede abrir con Microsoft Word por COM (PowerShell) y exportarlo
a PDF; en este equipo no hay LibreOffice.

## 8. Pendientes

**Del equipo de CTeI**
- Validar las 36 respuestas propuestas y el material (las preguntas están «por validar»).
- Plantilla editable del módulo 1 en Word (llegó en PDF).
- Corregir en el material: enlace roto del DANE (cartilla del módulo 3, referencia [5]); título
  cortado en las infografías de los módulos 3 y 5.
- Decidir: nota mínima (hoy 70), tamaño del banco (6 fijas o ampliar a 10 con selección al azar),
  cómo se entregan los talleres, quién firma la constancia y si lleva número de documento.
- Pasar GitHub, Supabase y el correo a cuentas institucionales.

**Técnicos (propuestos, no hechos)**
- Barajar el orden de las opciones: hoy en los módulos 2 a 6 la respuesta correcta sigue el patrón
  A, B, C, D, A, B. Requiere que el servidor conozca la permutación de cada intento.
- Descripción (texto alternativo) de cada infografía.
- Entrega de talleres en la plataforma; recordatorios por correo; filtros por entidad o municipio;
  respaldo descargable de la información.

**Riesgos del plan gratuito**
- Supabase pausa el proyecto tras 7 días sin uso (se reactiva desde el panel con «Restore»).
- 1 GB de archivos y unos 5 GB de descarga al mes.

## 9. Preferencias del practicante

- Español informal; respuestas claras y sin tecnicismos innecesarios.
- Prefiere que los cambios se hagan directamente y se publiquen en `main`, con pruebas antes.
- Valora que la interfaz no «salte» ni se vea desprolija.
- Antes de borrar datos o cambiar algo grande en Supabase, explicarle qué hace y en qué orden.
- Sus informes van en Word, con el formato de los anteriores (Arial, carta, encabezados azul
  `1F4E79`), y se revisan convertidos a PDF antes de entregarlos.

# Plan — Perfil de GitHub de Javier (`Jgm527/Jgm527`)

Estado: **publicado (fases 0–2 completadas)** · Fecha: 2026-12-27 · Último commit de publicación: `83c8d0c`

## 1. Objetivo

Un README de perfil con efecto "wow", hecho a medida y coherente con el portfolio
(`jgm-portfolio.vercel.app`) y la identidad visual del Brain:

- **HeyDavid** → radar de aproximación como cabecera y tarjetas de proyecto SVG hechas a mano.
- **42si** → galería de contribuciones animada (escenas sobre la gráfica de commits).
- Texto breve en inglés, tono del portfolio: *"Building with AI, not AI building."*

## 2. Decisiones de diseño

### Paleta (de `identidad-visual-personal`)

| Rol | Oscuro | Claro |
| --- | --- | --- |
| Fondo | `#060608` | `#f2efe9` |
| Superficie | `#0b101c` | `#fbfaf7` |
| Texto | `#e8e8ed` | `#0c0f15` |
| Acento (azul Airbus) | `#0066cc` | `#0066cc` |
| Brillo / radar | `#29b6ff` / `#0099ff` | `#0077b6` |
| Acento cálido (mira, cursor) | `#ffb454` | `#c2410c` |

### Tipografía

- **Inter** (texto y nombre) + **JetBrains Mono** (etiquetas HUD y metadatos).
- Todos los textos se convierten a **paths**: el SVG se ve igual en cualquier máquina sin depender de fuentes.
- TTFs estáticos en `assets/fonts/` con sus licencias OFL. `scripts/prepare_fonts.py` documenta cómo se generaron desde las variables de Google Fonts.

### Piezas

| Pieza | Archivo | Tamaño | Animación |
| --- | --- | --- | --- |
| Hero "approach radar" | `assets/hero-{dark,light}.svg` | 1280×440, ~87 KB | Barrido SMIL (7 s), blips y bloqueo por CSS, brillo, cursor parpadeante, grano |
| Tarjetas de proyecto (4) | `assets/cards/card-{slug}-{dark,light}.svg` | 600×196, 31–45 KB | Barrido del glifo y latido del estado |
| Banner de contacto | `assets/contact-{dark,light}.svg` | 1280×248, ~72 KB | Ondas azules a la deriva, punto "open to work" que late, flecha del botón que avanza |
| Galería de contribuciones | rama `output`: `ambient.svg`, `ambient-dark.svg` | 753 px ancho | 10 escenas cada 15 s, generado a diario por Action |
| Texto, stack y contacto | `README.md` | — | Markdown + `<picture>` para claro/oscuro |

Reglas comunes: SVG referenciado con `<img>` (GitHub no permite JS ni CSS en el README),
`prefers-reduced-motion` respetado y estado final legible sin animación.

### Datos del radar (`scripts/build_hero.py` → `CONFIG`)

- Nombre: `javier guisande` · Etiqueta: `DEVELOPER · VIGO, SPAIN`
- Frase: *building with ai, not ai building — web, automation and systems, from idea to interface.*
- Meta: `MANEVA · 1ST INNOVATECH FP 2026 · OPEN TO WORK`
- HUD: `APPROACH RADAR` · `42.24°N 8.72°W` (Vigo) · 5 contactos
- Contactos: `MANEVA`, `MOODLE`, `ATC-79`, `ATLANTIC`, `VAULT` · bajo mira: `MANEVA`

### Proyectos en las tarjetas (`scripts/build_cards.py` → `PROJECTS`)

Todas las tarjetas enlazan a un **repositorio público** (decisión del 2026-12-27).

| # | Tarjeta | Enlace | Estado |
| --- | --- | --- | --- |
| 01 | Maneva — AI agents that run a hair salon | repo `Jgm527/Maneva` | 1ST PLACE · 2026 |
| 02 | Terminal ATC-79 — A 1970s air-traffic terminal you run by typing | repo `Jgm527/Terminal-ATC-79` | JAVA · POSTGRESQL |
| 03 | Atlantic Airlines — PostgreSQL to MongoDB, every choice justified | repo `Jgm527/atlantic-airlines` | 33,860 DOCUMENTS |
| 04 | MoodleScraper — A Python scraper that downloads Moodle course files | repo `Jgm527/MoodleScraper` | PYTHON · SCRAPER |

Impacthon Santiago no tiene repo público propio, así que su tarjeta se sustituyó por MoodleScraper.
El 2.º puesto se mantiene en el texto del README (sección *Also* → Awards).

## 3. Estructura del repositorio

```
ghprofile/                       ← repo local; remoto será Jgm527/Jgm527
├─ README.md                     ← perfil visible en github.com/Jgm527
├─ PLAN.md                       ← este documento
├─ LICENSE                       ← MIT (código propio)
├─ THIRD_PARTY_NOTICES.md        ← créditos MIT de HeyDavid y 42si + fuentes OFL
├─ .gitignore
├─ .github/workflows/
│  ├─ gallery.yml                ← diario: galería de contribuciones → rama output
│  └─ render.yml                 ← re-renderiza hero y tarjetas al cambiar scripts
├─ assets/
│  ├─ hero-dark.svg / hero-light.svg
│  ├─ cards/card-{slug}-{dark,light}.svg
│  ├─ contact-dark.svg / contact-light.svg
│  └─ fonts/ (4 TTF + 2 OFL)
├─ scripts/
│  ├─ build_hero.py              ← radar (adaptado de HeyDavid)
│  ├─ build_cards.py             ← tarjetas (adaptado de HeyDavid)
│  ├─ build_contact.py           ← banner final de contacto (propio)
│  ├─ typeset.py                 ← texto → paths con fontTools
│  ├─ prepare_fonts.py           ← genera los TTF estáticos (una vez)
│  └─ requirements.txt           ← fonttools
└─ preview/index.html            ← vista local con selector oscuro/claro
```

## 4. Fases

### Fase 0 — Base local (completada)

- [x] `git init -b main` en esta carpeta (sin commits todavía).
- [x] Fuentes Inter + JetBrains Mono descargadas, instanciadas a Regular/Bold y licencias OFL.
- [x] `scripts/build_hero.py` adaptado con la paleta y los datos de Javier.
- [x] `scripts/build_cards.py` con 4 proyectos en oscuro y claro.
- [x] `README.md` con hero, intro, 4 tarjetas, stack, actividad y contacto.
- [x] Workflows `gallery.yml` y `render.yml`.
- [x] Licencias, créditos, `.gitignore` y `requirements.txt`.
- [x] `preview/index.html` para revisar en local.
- [x] Revisión técnica: SVG bien formados, capturas headless en oscuro/claro y con `prefers-reduced-motion`, enlaces del portfolio con HTTP 200.

### Fase 1 — Revisión local (ahora)

- [ ] Abrir `preview/index.html` en el navegador y cambiar entre oscuro y claro (también `?theme=light`).
- [ ] Revisar textos, colores y contactos del radar; ajustar `CONFIG` o `PROJECTS` si algo no convence.
- [ ] Re-ejecutar `scripts/build_hero.py` y `scripts/build_cards.py`.
- [ ] Primer commit local.

### Fase 2 — Publicar en GitHub (completada el 2026-12-27)

- [x] Repo `Jgm527/Jgm527` (público) ya existía con un README inicial; se hizo `git fetch origin` y rebase conservando nuestro README.
- [x] Remoto `origin` añadido y `main` subido (`83c8d0c`).
- [x] Workflow permissions en **Read and write** vía API (`default_workflow_permissions: write`).
- [x] `Render SVG assets` ejecutado con éxito en el primer push (sin cambios pendientes).
- [x] **Incidencia resuelta**: `42si/contribution-gallery@v1` no existe (el repo no tiene tags ni `dist/`). `gallery.yml` ahora hace checkout del commit `1c98ac1b8161ff9d6a3171ae4049674d1fca107f`, instala dependencias y ejecuta su CLI `--mode ambient` en claro y oscuro.
- [x] `Contribution gallery` ejecutado a mano: run `52151954428`, **success**. Rama `output` creada con `ambient.svg` (332.711 B) y `ambient-dark.svg` (332.664 B).
- [x] Verificado en `https://github.com/Jgm527` (captura headless): hero, intro, 4 tarjetas, stack/Also y galería cargan; todas las URLs raw responden 200.
- [ ] Ajustes de perfil pendientes (no pedidos aún): bio ("Developer · web, AI & automation · Vigo"), enlace al portfolio y **pins** recomendados: Maneva, Terminal-ATC-79, Atlantic Airlines (si es público), MoodleScrapper, Jgm-portfolio, Impacthon (si existe repo público).
- [ ] Revisar en móvil y en tema claro real desde el navegador.

### Fase 3 — Extras opcionales (decidir después de publicar)

- [ ] **Tarjetas de stats, lenguajes, racha y trofeos** al estilo 42si. Ojo: su Action solo genera `ambient`/`splatoon`; esas tarjetas salen de la API de su repo. Opciones: desplegar esa API en Vercel con token propio, o hacer tarjetas propias en Python con la misma estética (preferible a largo plazo).
- [ ] **Tira de señal / osciloscopio** (adaptar `signal.py`) con el stack o "now playing".
- [ ] **Tarjetas de proyecto con más datos** o una quinta tarjeta (MoodleScrapper, portfolio).
- [ ] **Vídeo corto** (subido a GitHub, no enlazado) si se quiere una demo animada del radar.
- [ ] **CV en PDF** dentro del repo y enlace en contacto (comprobar que el PDF existe).
- [ ] Copiar `dist/index.js` de contribution-gallery al repo si se quiere eliminar la dependencia de `@v1`.

## 5. Operación y mantenimiento

- **Diario**: `gallery.yml` a las 03:17 UTC regenera la galería con los datos de contribuciones.
- **Manual**: Actions → *Contribution gallery* → *Run workflow*; o *Render SVG assets* para hero/tarjetas.
- **GitHub pausa workflows programados** en repos públicos tras 60 días sin actividad: si la galería deja de cambiar, reactivar en la pestaña Actions.
- **Añadir proyecto**: editar `PROJECTS` en `scripts/build_cards.py`, añadir su celda en la tabla del README, ejecutar `python scripts/build_cards.py`, commit.
- **Añadir contacto al radar**: editar `contacts`/`tracked` en `CONFIG` de `scripts/build_hero.py`, ejecutar el script.
- **Imágenes**: las de `assets/` se actualizan al commitear. Las de la rama `output` pueden tardar por la caché de GitHub; no hace falta tocar nada más.
- **No commitear nunca**: `.venv/`, tokens, `.env`.

## 6. Riesgos y mitigaciones

| Riesgo | Mitigación |
| --- | --- |
| El Action `42si/contribution-gallery@v1` no existe (verificado) o el CLI cambia | `gallery.yml` no usa el Action: hace checkout del commit `1c98ac1b8161ff9d6a3171ae4049674d1fca107f` y ejecuta su CLI. Si el repo upstream desaparece, se puede copiar el código o los SVG generados a `assets/` y apuntar el README ahí. |
| La rama `output` no existe antes de la primera ejecución | Ejecutar el workflow manualmente antes de compartir el perfil. |
| Falta permiso de escritura en Actions | Activar *Read and write* en Settings → Actions → General. |
| El repo no se llama igual que el usuario | Debe ser exactamente `Jgm527/Jgm527`; si no, GitHub no muestra el README en el perfil. |
| Enlaces del portfolio rotos | Verificar las 3 URLs de portfolio y el repo de ATC-79 antes de publicar; sustituir si cambian. |
| Texto de una tarjeta se sale | `text_paths` no parte líneas: acortar `desc`/`domain` y reconstruir. |
| Peso o lentitud | Hero 87 KB; revisar que no se añadan animaciones continuas pesadas en el futuro. |
| Accesibilidad | Alt en todas las imágenes, `aria-label` en SVG, `prefers-reduced-motion` en hero y tarjetas. |
| Caché de imágenes externas | Añadir `?v=N` a URLs de terceros si se usan; las locales no lo necesitan. |

## 7. Comandos locales

```bash
# entorno (ya creado en .venv, ignorado por git)
.venv/Scripts/python.exe -m pip install -r scripts/requirements.txt

# reconstruir SVG
.venv/Scripts/python.exe scripts/build_hero.py
.venv/Scripts/python.exe scripts/build_cards.py

# vista previa
start preview/index.html

# estado git
git status
```

## 8. Criterio de terminado

- [ ] `README.md` renderiza en github.com/Jgm527 con hero, 4 tarjetas y galería visibles en oscuro y claro.
- [ ] La galería de la rama `output` existe y tiene menos de 24 h.
- [ ] No hay enlaces ni imágenes rotas; los pins apuntan a los mejores repos.
- [ ] El perfil se lee bien en móvil (solo cabecera, intro y primer proyecto en la primera pantalla).
- [ ] `git status` limpio; workflow de render sin cambios pendientes.

## 9. Cohesión con el portfolio — blanco y negro + toques azules (2026-12-27)

Sustituye al primer intento glass (rama `design/glass`, fusionada en `e7fe260` y luego superada). La identidad sale de los tokens reales de `jgm-portfolio.vercel.app`:

- **Colores**: oscuro `#0d0d0d` / superficie `#161616` / tinta `#f2efe9` / gris `#a09b93` / línea `#ffffff` al 16 % / acento azul hielo `#7fd6ff`. Claro: papel `#f2efe9` / superficie `#e9e5dd` / tinta `#0d0d0d` / gris `#56524c` / línea `#0d0d0d` al 17 % / acento `#0b6c8f`.
- **Tipografía**: Anybody (display, títulos y numerales), Inter (cuerpo) y JetBrains Mono (etiquetas). `scripts/prepare_fonts.py` instancia `Anybody-Bold.ttf` desde la variable OFL incluida en `assets/fonts/`.
- **Superficies planas**: fuera desenfoques, orbes, grano y ondas. Todo son rectángulos redondeados (rx 18) con borde fino; fuera del redondeo el SVG es transparente, así las esquinas quedan limpias sobre cualquier fondo.
- **Hero**: editorial a dos columnas. Izquierda: eyebrow azul, nombre en Anybody, tagline, meta. Derecha: radar monocromo (anillos y ticks en tinta), barrido y bloqueo activo en azul hielo, HUD arriba a la derecha con píldora `TRACKING › MANEVA` opaca. Cada contacto tiene posición y etiqueta fijadas a mano, con un pequeño fondo plano para que anillos o pings nunca crucen el texto. Sin cursor parpadeante.
- **Tarjetas**: superficie `#161616`/`#e9e5dd`, punto azul pulsante, estado en tinta, tag en gris, título Anybody, descripción Inter, hairline, flecha azul + dominio y numeral grande de fondo (01–04) al estilo del portfolio.
- **Contacto**: mismo lenguaje; titular en Anybody autoajustado con hueco fijo hasta la píldora, punto final azul, eyebrow azul con cuadradito, botón en tinta con texto del color del fondo (sin azul) y sociales debajo.
- **Animaciones**: solo CSS, todas se detienen con `prefers-reduced-motion`.
- **README**: la galería de contribuciones (svg nativo 753×241) pasa a `width="1280"` para ocupar exactamente lo mismo que el banner de contacto (ambos al 100 % de la columna).

Para volver al diseño anterior al experimento: `git revert` del merge `e7fe260` y de este commit.

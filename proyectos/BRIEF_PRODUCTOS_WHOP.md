# Brief: product videos for Whop (e-commerce, estética, constructora)

Three **16:9** videos, one per repo, to **sell** on our Whop. Each presents the repo **as a product**:
- what it is;
- who it is for;
- the problem it solves;
- how it is used day to day, shown working.

These are **not** install tutorials, and **no** mention of price, course, Whop, discounts or "inscríbete".

| Video | Repo | Project folder |
|---|---|---|
| E-commerce | https://github.com/Bizzgrowth/bizzgrowth-ecommerce | `~/Documentos/bizzcut/proyectos/producto-ecommerce/` |
| Estética | https://github.com/Bizzgrowth/bizzgrowth-estetica | `~/Documentos/bizzcut/proyectos/producto-estetica/` |
| Constructora | https://github.com/Bizzgrowth/bizzgrowth-constructora | `~/Documentos/bizzcut/proyectos/producto-constructora/` |

All three are based on Bizzgrowth CRM. The approved standard for style and pipeline is the CRM tutorial: `~/Documentos/bizzcut/proyectos/tutorial-crm/`.
- Look at `guion.md`, `video/` (scenes) and `salida/tutorial_crm.mp4`.
- BidStimate is another approved example: `~/Documentos/bizzcut/proyectos/tutorial-bidstimate/`.

## Mandatory style (user rules)
- **Screens:** real Mac screens, full-screen 16:9, made to be watched on a PC.
- **Real captures** of the product running. Never generic HTML boxes.
- **Camera:** gentle, moderate zooms that keep context, with a cursor and clicks. Slow pace, so it is clear what is happening.
- **No cropping:** never frame little pieces or crop away the rest.
- **No AI Challenge style:** none of its cream palette, cards or pills.
- **Opening:** briefly in GitHub, scrolling the real repo, then straight to the product working. No blurry hook before it.
- **Do NOT modify or personalize the repo** (user's decision, so it doesn't take longer). Show the product **exactly as it comes**, with the niche content the repo already brings: demo data, catalogue, stages, texts. Only load fictitious example data if the repo ships with it empty.
- **The core:** the use, as if it were a real business:
  - a WhatsApp conversation where the AI agent serves the customer, on an iPhone next to the panel;
  - the result appearing live in the CRM.
  - Examples by niche:
    - **E-commerce:** stock by size and colour, an order closed in the chat, "¿dónde está mi pedido?", cash-on-delivery confirmed.
    - **Estética:** an inquiry that becomes an appointment with a deposit, reminders, referral to the doctor.
    - **Constructora:** a site visit booked, a quote from a voice note, construction progress with photos.
- **No personal data.** Customers, phone numbers and names on screen are fictitious and believable. No real accounts or keys.
- **Never mention Jonathan.**
- **Never use** the phrase "Porque el futuro de los negocios no es tener más herramientas…".
- **Spanish:** real Spanish, with the terms people say in English kept in English (dashboard, lead, pipeline).

## Workflow the user asked for (important)
1. Clone the repo into `repo/` inside your folder. Read the README and code until you understand what it solves and how it is used, then bring it up locally to capture it.
2. Write the **script with timings** (`guion.md`): voice text per scene and what is on screen. **Do not show it to the user yet.**
   - Length: **75–110 s**.
   - Arc: hook with the sector's problem → GitHub → the product in action (2–4 key moments) → what it solves / result → short closing with the product name. No price, no course.
3. Build the scenes and render the video **SILENT**, timed to that script. The user wants to "solo encimarle la voz y listo".
   - **Pacing:** each block must fit the natural speed of Dayanne's voice in ElevenLabs. Calibrate the speed using the voice and transcript of the approved tutorials (`tutorial-crm/voz/`, `tutorial-bidstimate/voz/`).
   - **Guide track:** to check each block fits, you may generate a temporary guide voice with the API: voice `AhekHjUBPLXe4SvccrQL`, model `eleven_multilingual_v2`, key in `~/.config/elevenlabs.env`, loaded with `set -a; . ~/.config/elevenlabs.env; set +a`, never printed. The guide is for timing only: it is not delivered and does not go into the final video.
   - Leave a 0.3–0.6 s margin between blocks.
4. Deliver:
   - `salida/<producto>.mp4`: silent, H.264 level 4.0 BT.709;
   - `salida/hoja_1fps.jpg`;
   - `salida/miniatura_<producto>.png`;
   - the final `guion.md`, with the exact text the user will paste into ElevenLabs, split into blocks with their time windows.

## Machine (RX 560, 15 GB; the user is working on it)
- **Heavy processes** run with `nice -n 15 ionice -c3`: Chrome, ffmpeg, render, docker build.
- **Rendering:** only with `~/Documentos/bizzcut/challenge/kit/herramientas/render.js --workers 1` (or the bizzcut `render.js`, which is the same one), under `flock /tmp/bizzcut-rend.lock`.
- **Local app stack** (docker, servers): only one agent at a time. Bring it up under `flock /tmp/bizzcut-app.lock`, capture everything you need in one session, and shut it down (`docker compose down`) before releasing the lock.
- Do not touch other people's containers already running (academy, bizzchat, bidstimate, etc.), and watch for port collisions.
- **Never open videos in a player.** Review with contact sheets and frames.
- **When done:** no servers, Chrome or containers of yours left running.
- No commits, push or PRs to any repo. Clone read-only and make the changes in your local copy only.

## Quality gates
- **Storyboard first:** full-resolution stills of every scene plus a contact sheet. Send them to the coordinator, together with the script draft, and **wait for approval** before the final render.
- **Final:**
  - 1 fps sheet;
  - no black or blank frames;
  - nothing broken or overflowing;
  - captures legible at 1080p;
  - exact duration matching the script's timings.

## 4th video: Abogados
| Abogados | https://github.com/Bizzgrowth/bizzgrowth-abogados | `~/Documentos/bizzcut/proyectos/producto-abogados/` |

Examples by niche: a WhatsApp inquiry that gets filtered (whether it's the firm's practice area), the initial consultation scheduled and paid, "¿cómo va mi caso?" answered with the real status, and hearing reminders. Use whatever the repo actually brings.

## Lessons from the first three (mandatory, they were all fixes)
- **GitHub opening and closing:** NEVER show the repo root (commit row "Bizzgrowth and claude", red CI ✕, "X minutes ago", logged-out GitHub header). Open directly on the README in Safari (title + tagline highlighted, then a slow scroll to the "Qué resuelve" table), and close on the README hero, same Safari, slow zoom.
- **Zooms on the panel:** the left edge of the zoom falls exactly on the sidebar border (or the zoom is reduced so the whole sidebar and the page title fit), and the top and bottom edges fall on white space. Never a half-cut word or title. If a view doesn't fit, leave it unzoomed and highlight what matters.
- **iPhone next to the panel:** it must cover the sidebar exactly, without cutting the page title or content (no "genda" or "resupuesto" peeking out).
- Reference result: `producto-constructora/salida/constructora.mp4` and `producto-estetica/salida/bizzgrowth_estetica.mp4`. Reuse their scene code and tools (iPhone, Safari, zooms, guide voice) instead of starting from zero.

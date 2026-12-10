# DontErase

**La pizarra que no necesita un cartel de "NO BORRAR".**

Una pizarra colaborativa en tiempo real para equipos en remoto. Todos escriben a la vez y, cuando termina la reunión, la IA escribe el acta por ti: de qué se habló, quién aportó qué y qué tareas quedaron pendientes.

🇬🇧 [Read in English](README.md)

> 🚧 En construcción. Lo estoy haciendo en público mientras aprendo Python. Puedes seguir el proceso en el [diario de aprendizaje](docs/aprendizaje.md).

## Por qué existe

En mi antiguo trabajo hacíamos las reuniones de pie, delante de una pizarra, rotulador en mano. Funcionaba: estábamos todos ahí, las ideas salían solas y el brainstorming era natural.

Pero tenía un problema. Como nadie quería perder lo que habíamos pensado, la pizarra se quedaba días con un "NO BORRAR" en la esquina. Era nuestra forma de tener memoria.

Hoy cada vez más equipos trabajan en remoto, y esa naturalidad se pierde entre videollamadas y documentos compartidos. Quería recuperarla desde casa: una pizarra donde todos escriben a la vez, en tiempo real, y que al terminar recuerde por ti lo que se habló.

Así nadie tiene que volver a escribir "NO BORRAR".

## Funcionalidades (previstas)

- **Colaboración en tiempo real:** varias personas editan el mismo tablero, con cursores y presencia en vivo.
- **Edición sin conflictos:** basada en CRDT (la misma idea que usan Figma y Notion).
- **Tableros y permisos:** propietario, editor y lector; compartir por enlace; historial de versiones.
- **Actas con IA:** resumen, aportaciones por persona y tareas con responsable, a partir de quién escribió qué y cuándo.
- **"¿Qué me he perdido?":** un resumen para quien entra tarde.

## Stack

| Capa | Tecnología |
|---|---|
| Frontend | React, TypeScript, Vite, Yjs |
| Backend | Python, FastAPI, WebSockets |
| Datos | PostgreSQL, Redis (pub/sub para escalar los WebSockets) |
| IA | Claude API |
| Infra | Docker, GitHub Actions |
| Tests | pytest, Playwright (E2E con varios navegadores) |

## Hoja de ruta

- [ ] **Fase 0 · Esqueleto:** repo, Docker Compose (Postgres + Redis), README
- [ ] **Fase 1 · Pizarra en vivo:** login, notas y texto, sincronización en tiempo real, cursores, presencia
- [ ] **Fase 2 · Compartir:** roles, enlaces, historial de versiones
- [ ] **Fase 3 · Actas con IA:** registro de autoría, resumen de la reunión, tareas pendientes
- [ ] **Fase 4 · Extras:** dibujo libre, exportar a PDF, boceto a diagrama

## Ejecutar en local

### Requisitos

| Herramienta | macOS | Windows |
|---|---|---|
| [Docker Desktop](https://www.docker.com/products/docker-desktop/) | Descarga desde la web | Descarga desde la web (necesita la virtualización activada en la BIOS) |
| [uv](https://docs.astral.sh/uv/) (proyectos Python) | `brew install uv` | `winget install --id=astral-sh.uv -e` |
| [Node.js](https://nodejs.org/) 24+ | `brew install node` | `winget install OpenJS.NodeJS` |

uv instala por ti la versión de Python adecuada.

### Arrancar

```bash
git clone https://github.com/Skahrr/dont-erase.git
cd dont-erase
cp .env.example .env
docker compose up -d   # arranca PostgreSQL y Redis
```

### Backend

```bash
cd backend
uv run fastapi dev main.py
```

Después abre http://127.0.0.1:8000/health.

Las instrucciones del frontend se añadirán cuando exista.

## Licencia

[MIT](LICENSE)

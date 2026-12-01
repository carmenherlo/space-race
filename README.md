# Space Race

Juego de mesa espacial para jugar en una tablet o un ordenador, de 1 a 6 jugadores.
Cada jugador elige su avatar, su nombre y la dificultad de sus preguntas. El juego lo
recuerda para la próxima partida en ese mismo dispositivo.

Dos tableros: **Space Race** (28 casillas) y **Space Race Expanded** (68 casillas).
Modos: **Carrera** (dado y casillas especiales) y **Sabelotodo** (una pregunta de tu nivel;
si aciertas, tiras el dado y cuentan las casillas especiales). Una voz lee las cartas en voz alta.

![El menú: elige tablero](docs/screenshots/menu.webp)

| Una partida en marcha | Una casilla especial |
|---|---|
| ![El tablero largo con cuatro fichas](docs/screenshots/partida.webp) | ![Carta de casilla: ¡Propulsores a tope!](docs/screenshots/carta.webp) |

## Ponerlo en marcha (Docker)

```bash
docker compose up -d --build         # → http://localhost:8100
```

Los juegos, las preguntas y los avatares ya vienen con la app.

- **Avatares:** en `content/avatars/`, en `content/avatars/` (dibujos de
  [irasutoya](https://www.irasutoya.com/), ver [créditos](content/avatars/README.md)). Para
  añadir uno: `python scripts/convert_avatars.py <imagen>` (lo copia a 600 px en WebP). Su
  color, opcional, en `content/avatars/colors.yaml`, y su nombre por defecto en `names.yaml`:
  ```yaml
  pollito.webp: "#ffd60a"
  ```
  Un avatar sin perfil sale con ese nombre (y nivel 🐣); lo que se cambie en la página
  Perfiles queda guardado en `data/profiles.yaml` y manda sobre esto.

- **Zona "🛠️ Desarrollo"** (las páginas de pruebas, abajo en el menú): pide una contraseña.
  Se pone en un archivo `.env` (no va a git; plantilla en `.env.example`):
  ```
  SPACE_RACE_DEV_PASSWORD=tu-contraseña
  ```
  Sin contraseña, la zona queda cerrada para todos.

Tras cambiar un `game.yaml`, las preguntas o los avatares: `docker compose up -d --build`
(van dentro de la imagen). Cómo se escribe un juego: [docs/game-yaml.md](docs/game-yaml.md).

## Desarrollo

Con el entorno `.venv` del proyecto (uv):

```bash
uv venv && uv pip install -r requirements.txt -r requirements-dev.txt   # una vez
source .venv/bin/activate
bash dev.sh            # → http://localhost:8101
python -m pytest
node --test "tests/js/*.test.mjs"
```

Para tener voz en desarrollo, el modelo de Piper va en `data/voices/`
(`es_ES-sharvard-medium.onnx` y su `.onnx.json`). Sin él, se usa la voz del navegador.

## Dónde está cada cosa

| Carpeta | Qué hay | ¿En git? |
|---|---|---|
| `app/` | El servidor (Python): `main.py` las rutas · `game.py` lee y comprueba los `game.yaml` · `avatars.py` · `profiles.py` los perfiles · `voice.py` la voz | Sí |
| `app/static/` | La web: `games.html` (menú) · `profiles.html` (perfiles) · `game.html` + `js/game.js` y `js/game/` (el juego, un módulo por parte) · `css/` · `pruebas/` (zona Desarrollo) | Sí |
| `content/games/` | `general-rules.md` (las normas comunes a todos los tableros) y `square-types.yaml` (los tipos de casilla especial) | Sí |
| `content/games/<juego>/` | Cada juego, todos con la misma forma: `game.yaml` (lo que lee el juego), `rules.md` (sus normas), `board.webp` (el tablero) y `lights/` (lo que se ilumina) | Sí |
| `content/avatars/` | Los avatares (irasutoya), sus colores (`colors.yaml`) y nombres por defecto (`names.yaml`) | Sí |
| `content/questions/` | Los bancos de preguntas que usan los juegos (`general.yaml`; se leen en la página "Preguntas" del menú) | Sí |
| `docs/` | Cómo se escribe un juego (`game-yaml.md`) · el mando de la tele (`mando-tv.md`) · `screenshots/` (las capturas de este README) | Sí |
| `scripts/` | `convert_avatars.py`: prepara un avatar nuevo (600 px, WebP) | Sí |
| `tests/` | Las pruebas automáticas (`python -m pytest`) | Sí |
| `data/profiles.yaml` | Los perfiles: el nombre y el nivel de cada avatar (los escribe el juego) | **No** |
| `.env` | La contraseña de la zona Desarrollo | **No** |
| `data/voices/` | El modelo de voz, para desarrollo (Docker lo trae solo) | **No** |
| `data/personal/` | Tus notas: la app no lo lee | **No** |

Regla sencilla: **lo que es igual para todos va en `content/`; lo de tu casa, en `data/`**.

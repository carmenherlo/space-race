// The games page (games.html): one card per board game in content/games (api/games, see
// app/game.py). A tap opens that game (game.html?game=its-id). A game whose game.yaml has
// a mistake is shown greyed out, so it is clear why it does not open.

import { setUpFullscreen } from "./fullscreen.js";

const elements = {
  status: document.getElementById("status"),
  games: document.getElementById("games"),
  gameTemplate: document.getElementById("game-template"),
  fullscreen: document.getElementById("fullscreen"),
  dev: document.getElementById("dev"),
  devLogin: document.getElementById("dev-login"),
  devForm: document.getElementById("dev-form"),
  devPassword: document.getElementById("dev-password"),
  devError: document.getElementById("dev-error"),
  devCancel: document.getElementById("dev-cancel"),
};

const DEV_AREA = "pruebas/index.html";

// The modes a game can be played in, as shown on its card (chosen later, in the setup).
const MODE_NAMES = { race: "🏁 Carrera", questions: "🧠 Sabelotodo" };

function renderGames(games) {
  const items = games.map((game) => {
    const node = elements.gameTemplate.content.firstElementChild.cloneNode(true);
    const card = node.querySelector(".game-card");
    node.querySelector(".game-card__title").textContent = game.title;
    const modes = (game.modes ?? []).filter((mode) => MODE_NAMES[mode]).map((mode) => {
      const label = document.createElement("span");
      label.className = "game-card__mode";
      label.textContent = MODE_NAMES[mode];
      return label;
    });
    node.querySelector(".game-card__modes").replaceChildren(...modes);
    const picture = node.querySelector(".game-card__picture");
    if (game.image_url) {
      const img = document.createElement("img");
      img.alt = "";
      img.decoding = "async";
      img.src = game.image_url;
      picture.append(img);
    } else {
      picture.textContent = "🎲"; // a game without a board picture
    }
    if (game.available) {
      card.href = `game.html?game=${encodeURIComponent(game.id)}`;
    } else {
      card.setAttribute("aria-disabled", "true");
      node.querySelector(".game-card__problem").hidden = false;
    }
    return node;
  });
  elements.games.replaceChildren(...items);
}

function showStatus(message, error) {
  if (error) {
    console.error(error);
  }
  elements.status.textContent = message ?? "";
  elements.status.hidden = !message;
}

// "Desarrollo": the test pages, behind a password the server checks (app/dev.py).
function setUpDev() {
  const close = () => {
    elements.devLogin.hidden = true;
    elements.devForm.reset();
    elements.devError.hidden = true;
  };
  elements.dev.addEventListener("click", async () => {
    const status = await fetch("api/dev", { cache: "no-store" }).then((r) => r.json()).catch(() => ({}));
    if (status.open) {
      location.href = DEV_AREA;
      return;
    }
    elements.devLogin.hidden = false;
    elements.devPassword.focus();
  });
  elements.devCancel.addEventListener("click", close);
  elements.devForm.addEventListener("submit", async (event) => {
    event.preventDefault();
    const response = await fetch("api/dev/login", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ password: elements.devPassword.value }),
    }).catch(() => null);
    if (response?.ok) {
      location.href = DEV_AREA;
      return;
    }
    elements.devError.textContent = response?.status === 401 ? "Contraseña incorrecta"
      : response?.status === 503 ? "No hay contraseña configurada en el servidor"
      : "No se ha podido comprobar";
    elements.devError.hidden = false;
    elements.devPassword.select();
  });
}

async function init() {
  setUpFullscreen(elements.fullscreen);
  setUpDev();
  try {
    const response = await fetch("api/games", { cache: "no-store" });
    if (!response.ok) {
      throw new Error(`${response.status} ${response.statusText}`);
    }
    const games = await response.json();
    if (games.length === 0) {
      showStatus("No hay ningún juego preparado (falta la carpeta content/games).");
      return;
    }
    renderGames(games);
  } catch (error) {
    showStatus("No se han podido cargar los juegos.", error);
  }
}

init();

// The "Desarrollo" area (pruebas/index.html): closing it forgets the password on this device.

document.getElementById("logout").addEventListener("click", async () => {
  await fetch("../api/dev/logout", { method: "POST" }).catch(() => {});
  location.href = "../games.html";
});

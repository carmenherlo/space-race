"""The "Desarrollo" area (app/dev.py): the test pages only with the password."""

from pathlib import Path

from fastapi.testclient import TestClient

from app.config import Settings
from app.main import create_app
from tests.conftest import GAMES


def client_with(tmp_path: Path, password: str | None) -> TestClient:
    settings = Settings(
        games_dir=GAMES,
        avatars_dir=tmp_path / "no-avatars",
        cache_dir=tmp_path / "cache",
        profiles_file=tmp_path / "profiles.yaml",
        voice_model=tmp_path / "no-voice.onnx",
        dev_password=password,
    )
    return TestClient(create_app(settings), follow_redirects=False)


def test_the_test_pages_are_closed_without_the_password(tmp_path: Path) -> None:
    with client_with(tmp_path, "secret") as client:
        assert client.get("/api/dev").json() == {"open": False}
        response = client.get("/pruebas/dado.html")
        assert response.status_code == 303
        assert response.headers["location"] == "../games.html"
        assert client.get("/games.html").status_code == 200


def test_the_right_password_opens_them(tmp_path: Path) -> None:
    with client_with(tmp_path, "secret") as client:
        assert client.post("/api/dev/login", json={"password": "wrong"}).status_code == 401
        assert client.post("/api/dev/login", json={"password": "secret"}).status_code == 204
        assert client.get("/api/dev").json() == {"open": True}
        assert client.get("/pruebas/dado.html").status_code == 200
        assert client.post("/api/dev/logout").status_code == 204
        client.cookies.clear()
        assert client.get("/pruebas/dado.html").status_code == 303


def test_without_a_password_set_the_area_stays_closed(tmp_path: Path) -> None:
    with client_with(tmp_path, None) as client:
        assert client.post("/api/dev/login", json={"password": ""}).status_code == 503
        assert client.get("/pruebas/dado.html").status_code == 303

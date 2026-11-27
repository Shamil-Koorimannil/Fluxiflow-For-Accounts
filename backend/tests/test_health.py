from unittest.mock import patch

from django.db import OperationalError
from django.test import Client


def test_health_is_independent_of_database(client: Client) -> None:
    response = client.get("/healthz")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_readiness_checks_database(client: Client) -> None:
    with patch("config.urls.connection") as connection:
        cursor = connection.cursor.return_value.__enter__.return_value
        response = client.get("/readyz")

    cursor.execute.assert_called_once_with("SELECT 1")
    assert response.status_code == 200


def test_readiness_returns_unavailable_when_database_is_down(client: Client) -> None:
    with patch("config.urls.connection") as connection:
        connection.cursor.side_effect = OperationalError
        response = client.get("/readyz")

    assert response.status_code == 503
    assert response.json() == {"status": "unavailable"}

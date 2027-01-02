from unittest.mock import patch
from app.clients.superjob import API_URL, fetch_vacancies

def test_fetch_vacancies():
    with patch("app.clients.superjob.httpx.get") as mock_get:
        mock_get.return_value.json.return_value = {
    "objects": [
        {"id": 1, "profession": "Python Developer"},
        {"id": 2, "profession": "Backend Developer"}
    ]
}
        result = fetch_vacancies("Python", 2)
        assert result == [
    {"id": 1, "profession": "Python Developer"},
    {"id": 2, "profession": "Backend Developer"}
]
        mock_get.assert_called_once()
        args, kwargs = mock_get.call_args
        assert args[0] == API_URL
        assert "X-Api-App-Id" in kwargs["headers"]
        assert kwargs["params"] == {"keyword": "Python", "count": 2}
        assert kwargs["timeout"] == 15

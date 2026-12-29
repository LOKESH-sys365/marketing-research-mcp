import asyncio

import pytest

import server

HTML = """<title>Acme | Home</title><meta name="description" content="Fast tools">
<header><h1>The <em>best</em> tool</h1></header><h2>Why us</h2>"""


@pytest.fixture
def fake_page(monkeypatch):
    async def fake_fetch(url):
        return HTML

    monkeypatch.setattr(server, "fetch_page", fake_fetch)


def test_table_escapes_pipes(fake_page):
    out = asyncio.run(server.compare_competitors(["https://acme.test"]))
    assert "Acme \\| Home" in out
    assert "The best tool" in out


def test_headings_keep_order(fake_page):
    out = asyncio.run(server.analyze_headers("https://acme.test"))
    assert out == "H1: The best tool\n  H2: Why us"


@pytest.mark.parametrize("url", ["http://127.0.0.1", "http://10.0.0.5", "file:///etc/passwd"])
def test_blocks_unsafe_urls(url):
    with pytest.raises(server.ToolError):
        asyncio.run(server.check_url(url))
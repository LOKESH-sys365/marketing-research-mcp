# Marketing Research MCP Server

Ask your AI assistant to compare competitor websites. This [Model Context Protocol](https://modelcontextprotocol.io) server fetches public pages and pulls out their titles, descriptions, headings and text.

```mermaid
flowchart LR
    A[You ask] --> B[AI assistant] --> C[This MCP server] --> D[Websites]
    D --> C --> B --> E[Comparison]
```

<img width="2160" height="2700" alt="image" src="https://github.com/user-attachments/assets/513240e7-fcca-48ff-9bfd-d1106548ec18" />


## Features
| Tool | What it does |
| --- | --- |
| `compare_competitors` | Compares title, description and H1 across sites |
| `scrape_page` | Returns cleaned page text (up to 5,000 characters) |
| `extract_meta` | Returns title, description, canonical URL and Open Graph tags |
| `analyze_headers` | Lists H1-H3 headings in page order |

Also included: a `competitive_analysis` prompt and a `template://competitive-brief` resource.

## Example
> Compare opera.com and brave.com

| URL | Title | Primary H1 |
| --- | --- | --- |
| https://www.opera.com | Opera Web Browser \| Faster, Safer, Smarter \| Opera | Your personal browser |
| https://brave.com | The browser that puts you first \| Brave | The browser that puts you first |

*Shortened sample: the description column is omitted, and sites change over time.*

## Setup
Requires Python 3.10+.

```bash
git clone https://github.com/YOUR-USERNAME/marketing-research-mcp.git
cd marketing-research-mcp
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### Connect to Claude Desktop
Add this to `claude_desktop_config.json`, using your own full paths, then restart the app.

```json
{
  "mcpServers": {
    "marketing-research": {
      "command": "/full/path/to/.venv/bin/python",
      "args": ["/full/path/to/server.py"]
    }
  }
}
```

On Windows, the command is `C:\\path\\to\\.venv\\Scripts\\python.exe`.

### Test with the MCP Inspector
Needs Node.js.

```bash
npx @modelcontextprotocol/inspector .venv/bin/python server.py
```

## Run tests
```bash
python -m pytest
```

## Limitations
- Pages that need JavaScript may return little text.
- URL checks block non-public addresses but do not fully prevent DNS rebinding.
- Scraped text is untrusted and could contain instructions aimed at the AI.
- Check a site's terms before scraping it.

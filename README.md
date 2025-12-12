# tenk

Talk to SEC filings with AI. Ask questions about 10-K and 10-Q filings, get answers with citations, and export to PDF/DOCX/Excel.

Built for hedge fund analysts who want fast, accurate, and thorough research.

## Features

- **Semantic search** over SEC filings (10-K, 10-Q)
- **Auto-downloads** filings from SEC EDGAR
- **Citations** with links to source documents
- **Stock data** via Yahoo Finance
- **Web search** for data not in filings
- **Excel generation** for tables and financial models
- **Export** answers to PDF, DOCX, or Excel
- **Conversation memory** with auto-summarization

## Requirements

- Python 3.10+
- OpenAI API key (set `OPENAI_API_KEY` environment variable)

## Installation

```bash
pip install tenk
```

Or from source:

```bash
git clone https://github.com/rallies-ai/tenk.git
cd tenk
pip install -e .
```

## Usage

**Interactive mode:**

```bash
tenk
```

**One-shot mode:**

```bash
tenk "What are Apple's main risk factors?"
```

## Examples

```
> What are NVIDIA's revenue segments?

> Compare AAPL and MSFT gross margins for 2024

> What does Tesla say about competition in their latest 10-K?

> Create an Excel file with Amazon's quarterly revenue for the past 2 years
```

## How it works

1. **Check available filings** - Queries SEC EDGAR to see what's available
2. **Download & index** - Downloads filings and chunks them into a local vector database (DuckDB)
3. **Semantic search** - Uses sentence-transformers to find relevant passages
4. **AI analysis** - Sends context to the LLM to generate answers with citations
5. **Export** - Optionally export answers to PDF, DOCX, or Excel

## Configuration

Config file is at `src/config.yaml`:

```yaml
model:
  name: gpt-5.2
  max_turns: 50

search:
  top_k: 10
  chunk_size: 3000
  chunk_overlap: 500

embeddings:
  model: all-MiniLM-L6-v2

edgar:
  identity: "Your Name your@email.com"  # Required by SEC EDGAR

database:
  path: db/filings.db

exports:
  dir: exports
```

**Note:** SEC EDGAR requires a valid user-agent identity. Update the `edgar.identity` field with your name and email.

## Data Storage

- **Filings database:** `db/filings.db` (DuckDB)
- **Exports:** `exports/` directory

Both are created automatically in your current working directory.

## License

GPL-3.0 - see [LICENSE](LICENSE)

## Built by

[Rallies.ai](https://rallies.ai)

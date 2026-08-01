# NyayaSaathi

NyayaSaathi is an AI legal aid assistant for common citizens. It retrieves relevant BNS, BNSS, and BSA provisions and explains likely charges, rights, and next legal steps in simple language.

## What This Project Does

- Converts legal documents into embeddings for semantic retrieval
- Retrieves relevant legal context for user queries
- Uses an LLM to generate grounded legal guidance
- Aims to support self-represented individuals with clear, practical information

## Tech Stack

- Python
- Groq (LLM)
- Pinecone (Vector Database)
- Sentence Transformers (Embeddings)
- FastAPI / Streamlit (planned app layers)

## Project Structure

```text
NyayaSaathi/
├── config.yaml
├── main.py
├── requirements.txt
├── data/
│   ├── raw/
│   └── processed/
├── logs/
├── src/
│   ├── agents/
│   ├── api/
│   ├── chunking/
│   ├── embeddings/
│   ├── ingestion/
│   ├── llm/
│   ├── prompts/
│   ├── retrieval/
│   ├── ui/
│   ├── utils/
│   └── vectordb/
└── tests/
```

## Quick Start

1. Create and activate a Python virtual environment
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Add your keys in `.env`:
   - `GROQ_API_KEY`
   - `PINECONE_API_KEY`
4. Run the project entry point:
   ```bash
   python main.py
   ```

## Status

This project is under active development and learning-first iteration.

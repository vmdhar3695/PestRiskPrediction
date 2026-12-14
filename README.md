# Pest Risk Prediction & Crop Protection Advisory System — Starter Project

This is a real, runnable starting point for your project — matches the phased plan in `docs/PROJECT_GUIDE.md`.

## Folder Structure

```text
PestRiskPrediction/
  .env.example
  .github/workflows/ci.yml
  .gitignore
  README.md
  app/streamlit_app.py
  backend/main.py
  data/README.md
  data/fetch_weather.py
  data/generate_labels.py
  docs/PROJECT_GUIDE.md
  docs/data_sources.md
  docs/research/Abstract.pdf
  docs/research/paper1.pdf
  docs/research/paper2.pdf
  docs/research/paper3.pdf
  ml/train_baseline.py
  ml/train_lstm.py
  rag/build_knowledge_base.py
  rag/generate_advisory.py
  rag/source_pdfs/.gitkeep
  requirements-dev.txt
  requirements.txt
  tests/test_validation.py
```

## First-Time Setup

```bash
# 1. Create a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Configure your local environment
cp .env.example .env
# then open .env and configure your local Ollama settings
```

## Run Order (matches your phased plan)

```bash
# Phase 1: get weather data
python data/fetch_weather.py --lat 16.3067 --lon 80.4365 --start 2023-01-01 --end 2024-12-31 --out data/weather.csv
# Then manually download pest + soil data (see data/README.md) and merge into data/merged_dataset.csv

# Phase 2: train baseline model
python ml/train_baseline.py --data data/merged_dataset.csv

# Phase 3: train LSTM model (compare its numbers against Phase 2 — this is Experiment 1)
python ml/train_lstm.py --data data/merged_dataset.csv

# Phase 5: build the RAG knowledge base
# (first, download PDFs from docs/data_sources.md into rag/source_pdfs/)
python rag/build_knowledge_base.py

# Phase 6: test the advisory generator (compare with vs without RAG — this is Experiment 2)
python rag/generate_advisory.py --question "What should I do about aphids on tomato in rainy season?"
python rag/generate_advisory.py --question "What should I do about aphids on tomato in rainy season?" --no-rag

# Phase 4 + 7: run the backend and dashboard together (two terminals)
uvicorn backend.main:app --reload
streamlit run app/streamlit_app.py
```

## What's Already Working vs. What You Need to Fill In

| Component | Status |
|---|---|
| Weather data fetch | ✅ Implemented, just run it |
| Pest/soil data | ⚠️ You need to download manually (links in `docs/data_sources.md`) and write a small merge script matching the shape in `data/README.md` |
| Baseline model | ✅ Implemented once you have `data/merged_dataset.csv` |
| LSTM model | ✅ Implemented, same data requirement |
| RAG knowledge base | ✅ Implemented once you download PDFs into `rag/source_pdfs/` |
| Advisory generation | ✅ Implemented once Ollama is running and configured in `.env` |
| Backend API | ✅ Implemented, has placeholder region data (edit `STUB_REGIONS` in `backend/main.py`) |
| Dashboard | ✅ Implemented, connects to the backend |
| WhatsApp alerts (Phase 8) | ❌ Not yet built — add once the core pipeline works |
| Feedback loop (Phase 8) | ❌ Not yet built — add once the core pipeline works |

## Next Immediate Step

Start with **Phase 1**: run `fetch_weather.py`, then go download one pest dataset and one soil dataset from `docs/data_sources.md`, and write the merge script. Everything else in this repo is ready and waiting for that merged CSV.


## Local LLM Setup

Install Ollama and download the required model:

    ollama pull llama3

Start Ollama before requesting crop advisories.

## Health Check

Start the FastAPI backend and visit:

    http://127.0.0.1:8000/health

The endpoint reports whether the trained model is available.

## Development and Testing

Python 3.11 is recommended for the pinned dependencies.

    pip install -r requirements-dev.txt
    python -m pytest tests -v

## Research Documents

The project abstract and reference papers are organized under:

    docs/research/

## Model Limitations

Rule-generated pest labels and placeholder soil values are
prototype data, not verified field observations.

The system is a research prototype and should not replace
professional agricultural advice.

Train the baseline model before requesting predictions.
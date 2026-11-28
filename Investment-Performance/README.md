# Driving Investment Performance through Grounded Synthesis

A PGP-AIML course project for a brokerage research workflow. The notebook builds a retrieval-augmented generation (RAG) prototype that answers plain-language questions using historical financial news, market prices, and SEC filings. Answers include citations and expose the retrieved evidence for review.

## Workflow

1. Prepare 760 news articles, 2,986 market-price records, and 27 filings. Split longer documents while preserving source metadata.
2. Build a persistent Chroma index with OpenAI embeddings and generate answers with GPT-4o-mini.
3. Evaluate the baseline and a GEPA-generated prompt with DeepEval. Compare three combinations of chunking, retrieval depth, and generation settings.
4. Select the approach using validation results, then assess it on a separate five-question held-out benchmark.

## Results

| Approach | Validation mean | Business question mean |
| --- | ---: | ---: |
| Baseline RAG | **0.855** | 0.734 |
| GEPA prompt with baseline retrieval | 0.786 | — |
| Precision-focused configuration | 0.826 | 0.735 |
| Balanced configuration | 0.849 | 0.710 |
| Context-heavy configuration | 0.819 | 0.700 |

The baseline was selected on validation performance. Its held-out mean was **0.804**, with **0.910 faithfulness** and **0.684 completeness**. A recurring gap was retrieval coverage across companies and source types. For example, the Amazon sentiment question retrieved news but missed the price records needed to confirm the market movement. These scores come from a small, historical course benchmark and an LLM judge.

## Run locally

The notebook defaults to the original project dataset bundled in `Financial_Dataset/`. The results above are from the original course run.

From the repository root:

```bash
cd Investment-Performance
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1` and copy the template with `Copy-Item .env.example .env`.

1. Set `OPENAI_API_KEY` in your local `.env`. Leave `OPENAI_BASE_URL` unset for the standard OpenAI API. A custom endpoint needs to support `text-embedding-3-small`, `gpt-4o-mini`, and `gpt-4o`, including the judge's evaluation requests.
2. Open [Investment_Analysis_RAG_Notebook.ipynb](Investment_Analysis_RAG_Notebook.ipynb) in VS Code or Jupyter with the project's virtual environment as the kernel and this folder as the working directory. Start at the imports cell if you installed dependencies above.
3. Run through the notebook. The full workflow makes paid API calls for embedding, answer generation, GEPA, and evaluation. It saves results in `artifacts/course/` and persists indexes in `chroma_db/`.

For a smaller trial, set `INVESTMENT_DATA_MODE=demo` in `.env`. The bundled demo uses fictional companies, prices, and filing excerpts and writes results to `artifacts/demo/`. The notebook's Markdown observations document the original course run. Fresh outputs report the results of the current run.

## Project structure

| Path | Purpose |
| --- | --- |
| `Investment_Analysis_RAG_Notebook.ipynb` | Data preparation, RAG, evaluation, tuning, and final inference |
| `Financial_Dataset/` | Original news, prices, filing text, and benchmark used for the project |
| `demo_data/` | Synthetic news, prices, filing-style text, and 20 benchmark questions |
| `requirements.txt` | Python dependencies |
| `.env.example` | Credential-free configuration template |

The repository excludes local credentials, generated HTML exports, vector indexes, and run artifacts. The published notebook has cleared outputs so readers can generate results in their own environment.

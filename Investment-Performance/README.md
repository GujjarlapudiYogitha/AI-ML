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

1. Use Python 3.12 with a virtual environment and run `python -m pip install -r requirements.txt` from this folder.
2. Create a local `.env` with `OPENAI_API_KEY` and `OPENAI_BASE_URL` for your course or compatible API endpoint. The endpoint must support the notebook's embedding, answer, and judge models.
3. Obtain the datasets from the course provider and place these files under `Financial_Dataset/`: `global_news.csv`, `stock_price_details.csv`, `sec_filings_10k.txt`, and `golden_benchmark_dataset.csv`.
4. Open [the notebook](UTAIGA_Project_2_Full_Code_Notebook.ipynb) in this folder with the project environment as its kernel. Run it from the imports cell onward if you installed the dependencies in step 1. Indexing and evaluation make API calls.

Course datasets, credentials, generated exports, local vector indexes, and evaluation artifacts stay local. Saved cell outputs are cleared from the GitHub copy because they can include passages from the course data. The tables above summarize the recorded run.

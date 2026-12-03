# Aurora Stays Policy Q&A

A PGP-AIML course project for an internal hotel support workflow. The notebook builds a retrieval-augmented generation (RAG) prototype that answers questions about bookings, refunds, amenities, and guest policies. Staff can review the retrieved policy excerpts and source filenames before using an answer.

## Workflow

1. Parse four policy PDFs with Docling and inspect the extracted Markdown and tables. Split the documents into 188 chunks while preserving PDF source metadata.
2. Embed the chunks with the hotel-policy embedding model and index them in FAISS. Retrieve passages for each question and use GPT-4o-mini to generate an answer grounded in those passages.
3. Score 10 evaluation questions and 10 separate test questions with DeepEval and a GPT-4o judge. Use the weighted scores to assign Auto Answer, Assisted Review, or Manual Lookup.
4. Deploy the Flask API and Streamlit interface in GitHub Codespaces. Check that both the app and API return the answer with supporting chunks.

## Results

| Metric | Evaluation mean | Held-out test mean | Target |
| --- | ---: | ---: | ---: |
| Faithfulness | 0.90 | **0.92** | 0.85 |
| Contextual Recall | 0.50 | 0.65 | 0.80 |
| Contextual Precision | 0.52 | 0.49 | 0.75 |
| Answer Relevancy | 0.69 | 0.71 | 0.75 |

The Auto Answer rate was **40% (4 of 10)** on the evaluation set and **50% (5 of 10)** on the held-out test set, meeting the routing target on the test set. Three cases on each set passed all four individual thresholds. These are small, LLM-judged course benchmarks. They do not establish how often hotel staff can resolve questions without manual lookup in practice.

Retrieval was the clearest area for improvement. For example, the ASH-CHI Loop check-in question retrieved early-arrival and late-departure guidance but missed the standard times. Before expanding the pilot, test chunking that keeps property names and column headings with their table rows, and keep refund exceptions in staff review. [View the Streamlit deployment screenshot](aurora_stays_streamlit.png).

## Run locally

From the repository root:

```bash
cd "Aurora Stays"
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install ipykernel
test -e config.json || cp config.example.json config.json
```

1. Set `OPENAI_API_KEY` and `OPENAI_API_BASE` in your local `config.json`. The endpoint must support GPT-4o-mini for generation and GPT-4o for judging.
2. Open [Aurora_Stays_Full_Code.ipynb](Aurora_Stays_Full_Code.ipynb) in VS Code or Jupyter with `.venv` as the kernel and this folder as the working directory. Run the package-installation cells, restart the kernel, and continue from the imports.
3. Run through the notebook. Answer generation and evaluation make API calls. The saved outputs show the original course run. The final inference cells require a running backend and the forwarded port described below.

## Deploy in GitHub Codespaces

Add `OPENAI_API_KEY` and `OPENAI_API_BASE` as Codespaces secrets for this repository. From the repository root in the Codespace terminal:

```bash
docker build -t aurora-backend "Aurora Stays/backend_files"
docker build -t aurora-frontend "Aurora Stays/frontend_files"

docker run -d --name aurora-backend --network host \
  -e OPENAI_API_KEY -e OPENAI_API_BASE aurora-backend
docker run -d --name aurora-frontend --network host aurora-frontend
```

Open port `8501` from the Codespace Ports tab to use Streamlit. Select **Answer + Relevant Chunks** to inspect the retrieved evidence. To run the notebook's inference cells from your computer, forward the private backend port with GitHub CLI in a separate local terminal:

```bash
gh codespace ports forward 7860:7860 -R GujjarlapudiYogitha/AI-ML
```

Keep the tunnel open while the notebook calls `http://127.0.0.1:7860`.

## Project structure

| Path | Purpose |
| --- | --- |
| `Aurora_Stays_Full_Code.ipynb` | Document ingestion, RAG, evaluation, and deployed inference |
| `Dataset/Data/` | Four hotel policy PDFs and separate evaluation and test CSVs |
| `backend_files/` | Flask API, RAG functions, saved FAISS index, and container configuration |
| `frontend_files/` | Streamlit app and container configuration |
| `aurora_stays_streamlit.png` | Screenshot of the deployed app with its answer and supporting chunks |
| `config.example.json` | Credential-free local configuration template |

Local credentials and evaluation caches are excluded from Git. The saved FAISS index is included so the deployed API can start without rebuilding it.

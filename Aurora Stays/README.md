# Aurora Stays Policy Q&A

An internal proof of concept that helps hotel staff answer policy questions and inspect the retrieved excerpts behind each answer.

## Full-Code notebook

Open [Aurora_Stays_Full_Code.ipynb](Aurora_Stays_Full_Code.ipynb) with the `Aurora Stays` folder as the notebook's working directory. The notebook covers document parsing, token-aware chunking, FAISS retrieval, answer generation, evaluation, and deployment.

- `Dataset/Data/` contains four policy PDFs and the evaluation and test CSVs.
- `backend_files/` contains the Flask API, RAG functions, Dockerfile, and saved FAISS index.
- `frontend_files/` contains the Streamlit app and its Dockerfile.
- `aurora_stays_streamlit.png` is the screenshot displayed in the notebook.

For a local run, use a Python 3.12 notebook kernel, run the package installation cells, and copy `config.example.json` to `config.json`. Fill in the API key and base URL locally. Keep `config.json` out of Git.

## Build and run in GitHub Codespaces

Add `OPENAI_API_KEY` and `OPENAI_API_BASE` as Codespaces secrets. From the repository root in the Codespace terminal, run:

```bash
docker build -t aurora-backend "Aurora Stays/backend_files"
docker build -t aurora-frontend "Aurora Stays/frontend_files"

docker run -d --name aurora-backend --network host \
  -e OPENAI_API_KEY -e OPENAI_API_BASE aurora-backend
docker run -d --name aurora-frontend --network host aurora-frontend
```

Open port `8501` from the Codespace Ports tab to use Streamlit. To run the notebook's inference cells from your Mac, forward port `7860` using GitHub CLI in a separate local terminal:

```bash
gh codespace ports forward 7860:7860 -R GujjarlapudiYogitha/AI-ML
```

Keep the tunnel open while the notebook calls `http://127.0.0.1:7860`. The saved notebook outputs show the original deployment and evaluation results.

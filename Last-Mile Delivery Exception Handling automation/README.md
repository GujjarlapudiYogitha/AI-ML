# Last-Mile Delivery Exception Handling Automation

A PGP-AIML course project for last-mile logistics operations. The notebook builds a multi-agent prototype that identifies actionable delivery exceptions, recommends a resolution based on operating policy, and drafts a customer notification. It records the decisions, reviewer feedback, and retrieved policy references for review.

## Workflow

1. Consolidate 13 delivery scans into 10 shipment cases, removing duplicate scans and routing routine events directly to completion.
2. Look up customer profiles and locker eligibility in SQLite. Index the playbook in Chroma using `all-MiniLM-L6-v2` embeddings and retrieve relevant policy for each exception.
3. Use LangGraph to coordinate resolution and communication agents with separate LLM critics. Apply deterministic escalation rules and generate a customer message suited to the customer's tier and preferred channel.
4. Compare workflow outputs with ground-truth labels and evaluate tool use, trajectory coherence, and latency.

## Results

| Metric | Final course run |
| --- | ---: |
| Task completion | **100% (10/10)** |
| Escalation accuracy | **100% (8/8 applicable cases)** |
| Tool-call accuracy | **100% (10/10)** |
| Mean trajectory coherence | **5.00/5** |
| Mean end-to-end latency | **6.58 seconds** |

The two routine cases bypassed retrieval and specialist agents. In one third-attempt case, the local locker was full, so the workflow flagged the shipment for supervisor review and treated locker rerouting as a pending option.

These figures come from the final course run on ten curated cases. Coherence was scored by an LLM judge. An earlier rerun produced different results, so the numbers describe a single evaluation run. The public notebook uses de-identified data and a demo playbook, and fresh runs can produce different metrics.

## Run locally

The notebook loads the bundled evaluation data from `data/` and uses `demo/playbook.txt` for retrieval. The data preserves the shipment scenarios and evaluation labels, with customer names and street addresses replaced.

From the repository root:

```bash
cd "Last-Mile Delivery Exception Handling automation"
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp config.example.json config.json
```

On Windows PowerShell, activate with `.\.venv\Scripts\Activate.ps1` and copy the template with `Copy-Item config.example.json config.json`.

1. Set `OPENAI_API_KEY` in your local `config.json`. The workflow uses `gpt-4o-mini` for generation and `gpt-4o` for validation and evaluation. LangSmith tracing is optional and disabled by default.
2. Open [Last_Mile_Delivery_Exception_Handling.ipynb](Last_Mile_Delivery_Exception_Handling.ipynb) in VS Code or Jupyter. Select the project's virtual environment as the kernel and use this folder as the working directory.
3. Run all cells. The first run downloads the embedding model from Hugging Face. Generation and evaluation make billable OpenAI API calls.

## Project structure

| Path | Purpose |
| --- | --- |
| `Last_Mile_Delivery_Exception_Handling.ipynb` | Data loading, retrieval, multi-agent workflow, and evaluation |
| `data/` | De-identified delivery logs, ground-truth labels, and customer and locker database |
| `demo/playbook.txt` | Demo delivery policies used for retrieval |
| `demo/generate_data.py` | Optional generator for a separate synthetic dataset |
| `requirements.txt` | Pinned Python dependencies |
| `config.example.json` | Configuration template with placeholder credentials |

The published notebook has cleared outputs so readers can generate results in their own environment. Local credentials, the original course playbook, and the HTML submission are excluded from the repository.

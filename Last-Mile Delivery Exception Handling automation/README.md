# Last-Mile Delivery Exception Handling Automation

A PGP-AIML proof of concept that uses LangGraph to triage delivery events, retrieve operating policy, recommend resolutions, and draft customer notifications. Separate critics review the proposed action and message, while a rule engine flags cases for supervisor review.

## Run the notebook

1. From the repository's root, open a terminal in this project folder:

   ```bash
   cd "Last-Mile Delivery Exception Handling automation"
   python3.12 -m venv .venv
   source .venv/bin/activate
   python -m pip install -r requirements.txt
   cp config.example.json config.json
   ```

   On Windows PowerShell, activate with `.\.venv\Scripts\Activate.ps1` and use `Copy-Item config.example.json config.json` to copy the template.

2. Set `OPENAI_API_KEY` in your local `config.json`. The notebook uses `gpt-4o-mini` for generation and `gpt-4o` for validation. Your API account needs access to both models. Running the notebook makes billable API calls. LangSmith tracing is optional and disabled by default.
3. Open [Last_Mile_Delivery_Exception_Handling.ipynb](Last_Mile_Delivery_Exception_Handling.ipynb) in VS Code with the Jupyter extension or in a Jupyter frontend. Select the `.venv` kernel and run all cells from this folder. The first run downloads the `all-MiniLM-L6-v2` embedding model from Hugging Face. The workflow diagram can fall back to Mermaid source if its renderer is unavailable.

## Project layout

| File | Purpose |
| --- | --- |
| `Last_Mile_Delivery_Exception_Handling.ipynb` | Workflow, tools, prompts, ten shipment tests, and evaluation |
| `requirements.txt` | Python 3.12 package versions |
| `config.example.json` | Template for a local configuration file |
| `data/` | De-identified delivery logs, ground-truth labels, and SQLite database used by default |
| `demo/generate_data.py` | Optional generator for a separate synthetic dataset |
| `demo/playbook.txt` | Demo policy indexed by the notebook for retrieval |

The bundled data retains the original event order, duplicate markers, ground-truth labels, and operational fields. Customer names, delivery street addresses, and locker street addresses have been replaced, with ZIP codes retained for locker lookup. The project uses the bundled demo playbook. The original course playbook, local configuration, and HTML submission stay local.

## Evaluation

The notebook reports task completion, escalation accuracy, tool use, reasoning coherence, and latency. Written observations summarize the original coursework run. Running the public notebook produces a fresh set of metrics, and LLM-driven results can vary. The workflow drafts recommendations and messages for evaluation.

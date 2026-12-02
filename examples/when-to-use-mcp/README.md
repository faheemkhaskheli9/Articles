# Inspect a training run over MCP

From this directory with Python 3.12, create an environment and run the local demo.

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python demo.py
python -m unittest discover -s tests -v
```

On Windows PowerShell activate with `.venv\Scripts\Activate.ps1`. The client launches the server with the same interpreter, discovers the tool and reads a fictional failed run. No model, credentials or network service is required after installation. Run tests from a repository checkout because the publishing checks also read the article and its HTML.

To try an MCP host that supports stdio, configure a local server with the absolute paths to the virtual environment's Python executable as the command and this directory's server.py as its only argument. Ask for the status of run-42. The fixture is public synthetic data and implements no identity or authorization system.

# Dependency troubleshooting

- `langchain==0.3.27` requires `langchain-core>=0.3.72,<1.0.0`.
- `langchain-core==1.1.0` is outside that range.
- `langchain-classic==1.0.0` and `langchain-text-splitters==1.0.0` also belong
  to the newer dependency family.

The `requirements.txt` keeps every LangChain package on the 0.3
family and imports legacy `ConversationBufferMemory` from `langchain.memory`.

## Clean recovery commands

From the project root, use Python 3.12 where possible:

```bash
deactivate  # harmless if no environment is active
rm -rf .venv
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python main.py --offline
```

On Windows, activate with `.venv\Scripts\activate`.

If `python3.12` is unavailable, use `python3`; this project supports Python
3.12+. Do not run the removal command outside the Hireflow Project directory.

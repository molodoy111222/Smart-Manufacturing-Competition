# auto_ansys_a

PyWorkbench + PyMechanical + PyDPF skeleton for LLM-driven FEA automation.

## Architecture

LLM / RAG
-> template retrieval
-> PyWorkbench orchestration
-> PyMechanical automation
-> solve
-> PyDPF result reading
-> visualization

## Install

```bash
pip install -r requirements.txt

StartServer()
$env:WB_PORT=
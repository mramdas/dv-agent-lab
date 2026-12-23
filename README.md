# DV agent lab

A small reference lab for **AI-Era Design Verification: From LLMs to Agentic Workflows**.

This repo is a **reference**. Use it in class so everyone starts from the same FIFO, the same failures and the same checks. After class, repeat the same method on your own block. Do not treat this FIFO as a finished verification environment.

The design is synthetic. Do not copy company RTL, specs or logs into it.

## Setup

1. Install Python 3.10 or newer.
2. Install [Verilator](https://verilator.org/). On Windows, if Verilator is not on `PATH`, the runner uses Verilator inside WSL Ubuntu:

```text
wsl -d Ubuntu -u root -- apt-get install -y verilator
```
3. Open this folder in Cursor. Cursor Free is the default agent. Claude Code is optional and needs a paid plan.

```text
python run.py doctor
python run.py smoke
```

`doctor` must print `doctor: PASS`. `smoke` must print `TEST PASS`.

## What is here

| Path | Purpose |
| --- | --- |
| `docs/fifo.md` | One-page FIFO spec |
| `rtl/sync_fifo.sv` | Synchronous FIFO |
| `tb/tb_fifo.sv` | Testbench with UVM-style messages |
| `run.py` | The only command you need |
| `logs/` | Saved runs |
| `reports/coverage.txt` | Coverage report |
| `mcp/regress_server.py` | Read-only regression MCP server |
| `labs/` | One card per lab |
| `solutions/` | Instructor reference results |
| `end-project/` | APB master/slave end project |

## Labs

| Lab | When | Goal |
| --- | --- | --- |
| [Lab 0](labs/lab0/README.md) | Before class | Setup |
| [Lab 1](labs/lab1/README.md) | Monday 4 Jan | Chat with an LLM about a FIFO failure |
| [Lab 2](labs/lab2/README.md) | Tuesday 5 Jan | Watch the agent loop and call MCP |
| [Lab 3](labs/lab3/README.md) | Wednesday 6 Jan | Instruction file, skill and hook |
| [Lab 4](labs/lab4/README.md) | Thursday 7 Jan | Steer the agent |
| [Lab 5](labs/lab5/README.md) | Friday 8 Jan | Spec to vplan and one assertion |
| [Weekend](labs/weekend/README.md) | 9–10 Jan | Triage and coverage |
| [Lab 6](labs/lab6/README.md) | Monday 11 Jan | Mini-eval and mutation |
| [End project](end-project/README.md) | After the cohort | Repeat the method on APB |

Each live lab is about 20 minutes. Work in pairs. One person drives. The other watches the diff.

## Commands

```text
python run.py doctor
python run.py smoke
python run.py test fill
python run.py test fill --variant full_late
python run.py regress
python run.py cover
python run.py test cover_close
```

`regress` rebuilds `regress.db` and the saved logs. A failing planted case is expected.

## How to use this repo

Follow the lab card for that evening. If the agent is slow or a laptop fails, use the saved logs and the matching folder in `solutions/`.

The solutions are a reference, not the only acceptable answer.

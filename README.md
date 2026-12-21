# API User Guide

Learn how to call a model from Python, check its answer and use it in a small experiment or a game. Start with a simulated response, then decide whether to use an installed local model or a paid service.

**[Download the complete guide as a ZIP](https://github.com/michellejdong/API-user-guide/archive/refs/heads/main.zip)** · [Browse the notebook](OpenAI_API_Lab.ipynb) · [Compare connections](images/API_Connection_Guide.png) · [Compare prices](images/API_Cost_Comparison.png)

## Start in a browser

1. Download the ZIP and extract it. The folder name may end in `-main`.
2. Double-click **OpenAI_API_Guide.html** in the extracted folder. GitHub’s file page displays source code. Your browser runs the interactive guide locally.
3. Press `/` to search the sidebar. Start with **What an API does**. Then try **Where to paste a key**, **Compare token rates**, **Independent agents** or **Play Last Light**.
4. The diagrams, calculators, code samples and game work offline. The guide never asks for your API key. Loading optional videos or opening documentation links connects to external websites.

### If a video will not play

Some browsers withhold the information YouTube requires when you open a local file. Use **Watch on YouTube** or run the included local preview. In Terminal, change to the extracted folder first. On a Mac you can type `cd ` with a trailing space, drag the folder into Terminal, then press Return.

```bash
python3 view_guide.py
```

Open [the local preview](http://127.0.0.1:8000/) in your browser. The script serves only the guide on the loopback interface. It has no model connection. Stop it with **Ctrl+C**. If port 8000 is occupied, run `python3 view_guide.py --port 0` and open the address it prints.

## What is in this folder?

| File | Use it for |
| --- | --- |
| [OpenAI_API_Guide.html](OpenAI_API_Guide.html) | Interactive lessons, searchable navigation, six optional videos, cost plots, swarm experiments and the Last Light game. Includes copies of the notebook and first-call script. |
| [OpenAI_API_Lab.ipynb](OpenAI_API_Lab.ipynb) | Guided Python exercises and 12 model connections. Live calls are disabled in the published defaults. |
| [first_call.py](first_call.py) | One terminal exercise with built-in Python tools. It prints a sample request and answer unless you choose `--live`. |
| [view_guide.py](view_guide.py) | Optional local preview for browsers that restrict embedded video playback. |
| [requirements.txt](requirements.txt) | Packages for running JupyterLab and the OpenAI notebook examples. |
| [images/Hidden_Prompt.png](images/Hidden_Prompt.png) | A mock-up showing the separate secret input in Jupyter and Terminal. |
| [images/API_Connection_Guide.png](images/API_Connection_Guide.png) | Service, route, model ID, endpoint and credential by provider. |
| [images/API_Cost_Comparison.png](images/API_Cost_Comparison.png) | Estimated costs for the same 9,600 requests at different rates. |
| [images/API_Cost_Drivers.png](images/API_Cost_Drivers.png) | Three plots about output length, repeated trials and sharing peer replies. |
| [.gitignore](.gitignore) | Excludes common secrets, virtual environments and working copies from Git. It cannot protect a key pasted into a tracked file. |

## First experiment in Terminal

Use Python 3.12 for the same environment as the notebook. Both scripts use the Python standard library. From the extracted folder, run the following commands.

```bash
python3 first_call.py
python3 first_call.py --order
```

The first prints a request body, the fixed answer `3` and a separate Python check. The second swaps two reviews. Both commands are offline. The sample answers illustrate how data flows and provide no evidence about real model performance.

## Run the notebook

### macOS or Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
jupyter lab OpenAI_API_Lab.ipynb
```

### Windows PowerShell

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\jupyter.exe lab OpenAI_API_Lab.ipynb
```

Installation needs internet access. Use a fresh copy of the notebook with the default flags. Run the cells from top to bottom with **Shift+Enter**. The original notebook can also run its offline exercises in an existing Python 3.12 Jupyter environment without any provider SDKs. Choose **Save Notebook As** to keep personal changes in `API-working.ipynb`. Check for saved outputs before sharing a notebook.

| Goal | Notebook section | Expected model requests |
| --- | --- | --- |
| Inspect a fake answer | 1–3 with the original defaults | 0 |
| Practice a hidden prompt | 2A, call `practice_hidden_input()` and enter `practice` | 0 |
| Connect one provider | 8A part E | 0 until you send a question |
| Ask one question | 8A part F on a live route | 1 |
| Give three agents private prompts | 8A part F2 with `RUN_PRIVATE` enabled | 3 |
| Use two model families on one platform | 8A part F4 with `RUN_MIXED` enabled | 2 |
| Compare initial, private and shared votes | 8A part G with `RUN_TEAM` enabled | 9 |
| Generate one radio line | 8A part H with `RUN_RADIO` enabled on a live route | 1 |

Counts assume completed calls without retries. The same project key can authorize all the agents on one service. Keep each agent’s messages and tools separate when studying private decisions. Sharing a key does not link conversations. Separate contexts do not guarantee statistically independent mistakes.

### Local practice with Ollama

Open [Ollama](https://ollama.com/) and run `ollama list`. If needed, `ollama pull qwen3:8b` downloads a model and requires internet access and disk space. In 8A part E choose `route = "ollama"`, then run F. This calls a local server on the same computer as the Python kernel and needs no cloud key. The `"deepseek"` example expects `deepseek-r1:14b` locally. The separate `"deepseek-cloud"` route sends prompts to a hosted service.

### Optional paid requests

Check current model access, [OpenAI API pricing](https://developers.openai.com/api/docs/pricing) and your project’s billing before making a live call. ChatGPT subscriptions and API billing are separate. The terminal examples below use OpenAI directly. Run just one command at a time.

```bash
python3 first_call.py --live
python3 first_call.py --live --ask
python3 first_call.py --live --order
```

The first two commands each attempt one request. The last attempts two. The question typed for `--ask` is visible. Enter your raw key only at the separate, masked key prompt in a trusted local session. No key is needed to view the guide.

For OpenAI in Jupyter, use `client = connect()` from lesson 2B, then run the request in lesson 3 once. If you previously ran all the default cells, the last cell disconnected the client. Reconnect before sending. For another provider, choose the corresponding route in 8A part E. Use the credential issued by the service receiving the request. The model IDs and access rules can change. Check the linked provider pages in the guide.

### Protect your credentials

- Never commit credentials or paste them into a model prompt, shared notebook, webpage, screenshot or support request. Never ship a private key in a game client.
- A bearer key can be used by whoever holds a valid copy, within its permissions. If exposed, revoke it with the provider and review usage.
- Keychain is optional. To use the Mac integration in the activated environment, install `python -m pip install keyring` and follow lesson 2. Another script using the same Python executable may be able to read an authorized item. Check the item’s access controls and run only trusted code.
- Shut down the Jupyter kernel after live experiments. Restore offline switches before running all cells again.

## Estimate the bill before scaling up

Multiply input and output tokens by their corresponding prices per million. Divide by one million, then add any separate tool, storage or service charges. Use billed token counts from a pilot. Prices shown in the guide are examples checked on December 21, 2026. Confirm live rates before relying on a budget.

![The effect of output length, repeated trials and peer communication on model costs](images/API_Cost_Drivers.png)

## Optional videos

The embedded players load on request using YouTube’s privacy-enhanced domain. Each lesson also has a direct watch link. The videos belong to their respective creators. Older examples may use different interfaces or model names.

| Chapter | Lesson | Creator |
| --- | --- | --- |
| 01 | [What is an API?](https://www.youtube.com/watch?v=Qw8qVSZEWBc) | IBM Technology |
| 02 | [Jupyter basics](https://www.youtube.com/watch?v=HW29067qVWk) | Corey Schafer |
| 03 | [Responses API demo](https://www.youtube.com/watch?v=hNr5EebepYs) | OpenAI |
| 05 | [How text is generated](https://www.youtube.com/watch?v=LPZh9BOjkQs) | 3Blue1Brown |
| 06 | [Agent workflows](https://www.youtube.com/watch?v=uhJJgc-0iTQ) | Anthropic |
| 08B | [Longer API course](https://www.youtube.com/watch?v=WXsD0ZgxjRw) | freeCodeCamp.org |

## Troubleshooting

| Symptom | Next check |
| --- | --- |
| The HTML looks like text | Extract the ZIP and open the file in a web browser. |
| Video shows a player error | Try the local preview or the direct YouTube link. Playback can depend on browser, region and creator settings. |
| `ModuleNotFoundError` | Select the kernel where you installed the dependencies. |
| HTTP 401 or 403 | Check the provider, key status and model permissions. Avoid printing credentials. |
| HTTP 429 | Check both spending limits and rate limits. Do not start an unlimited retry loop. |
| No local response | Open Ollama, check `ollama list` and confirm that the kernel is running on the same computer. |
| A model ID is unavailable | Check the provider’s model catalog. Recheck prices and request format when changing models. |
| A notebook asks for a key unexpectedly | Interrupt the cell and review the selected route, live flags and code before proceeding. |


# Echo · a public companion from the Mistik project

[![Code license: Apache 2.0](https://img.shields.io/badge/code-Apache%202.0-17665c)](LICENSE)
[![Release notes](https://img.shields.io/badge/release-v0.2.0-574282)](CHANGELOG.md)

Echo is a small Python web app for exploring how a conversational companion remembers information between sessions. Chat in your browser, inspect the memory indicators, and clear the local records when you want to start again.

<p align="center"><img src="assets/echo.jpg" width="270" alt="Echo companion portrait"></p>

**Code and media have different licenses.** Starting with v0.2.0, you can reuse Echo’s code commercially under [Apache 2.0](LICENSE). The separate artwork, animations and PDFs retain their [previous noncommercial terms](LICENSE-MEDIA.txt). See [what you can reuse](COMMERCIAL-LICENSING.md).

## Try Echo

You need Python 3, a writable project folder and a [Groq API key](https://console.groq.com/keys) for chat.

```sh
git clone https://github.com/obscuraknight/echo-mistik.git
cd echo-mistik
```

On Linux or macOS:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python echo.py
```

On Windows in PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe echo.py
```

Open [127.0.0.1:5000](http://127.0.0.1:5000) and enter your key in the interface. Check the [installation guide](installation) for troubleshooting. Model availability and quotas depend on your Groq account.

## A five-minute memory experiment

1. Give Echo a fictional preference, such as “My imaginary café is called Lantern.”
2. Have a few more exchanges. Echo can extract information in the background. Extraction is selective and may take time.
3. Restart the app in the same folder and ask for the café’s name. Compare the answer with the information actually saved.
4. Use the clear-memory control to remove the local records. Close any active conversations before starting another test.

A fluent answer alone cannot establish that the system remembered a fact. The [Mistikguard library](https://github.com/obscuraknight/mistikguard) explores how to check claims against evidence in a separate project.

## What stays on your computer

| Component | Behavior |
| --- | --- |
| Web interface | Flask listens on the loopback address. Keep it private to your computer. |
| Long-term memory | Echo writes selected facts to `echo_long_memory.json` beside the app. |
| Reflective notes | Echo writes generated notes to `echo_dreams.json` in the same folder. |
| Inference | Groq processes chat and background requests remotely. Those requests can include conversation history and saved context. |

Treat this as a single-user prototype. People using the same installation can share the same files. Keep keys, logs and memory files out of commits, screenshots and bug reports. Clearing local records cannot retract requests already sent to a provider.

## Echo and Mistik

Echo is a smaller public implementation of ideas from Mistik. The private Mistik desktop application has since developed its own storage, memory review, profile isolation, avatar and recovery workflows. Those systems are outside this repository. Echo has no access to Mistik’s private history.

- [Companion architecture essay](docs/Companion_AI_Architecture_Essay.pdf)
- [Mistik architecture report](docs/Mistik_Architecture_Report_v2.pdf)
- [Earlier design notes and comparison](https://github.com/obscuraknight/echo-mistik/blob/5b98505aca505a8684270ea63ce46c0f436c7032/README.md) · historical snapshot under earlier terms

## Build a code-only distribution

Run `python3 build_source.py` from the checkout, or `py build_source.py` on Windows. The standard-library builder creates `dist/echo-0.2.0-source.zip` from a fixed file list and verifies its contents. It excludes separate media, personal data and local settings. Echo uses its embedded SVG face without the optional images. GitHub’s automatic source archives include the full repository and have mixed licensing.

Run `python3 -m unittest discover` for the offline packaging checks. No chat credentials are needed. For contributions, describe the observed behavior, include synthetic reproduction steps and review the [upload checklist](UPLOAD-SAFETY-CHECKLIST.md).

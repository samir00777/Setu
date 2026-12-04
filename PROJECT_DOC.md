# Offline Voice-Controlled PC Assistant — Complete Project Document

> Goal: a "Jarvis"-style assistant whose **thinking runs 100% on your own Windows PC**, with **no cloud APIs, no network tools, no third-party AI agents** (your internet is used only by the websites/apps it operates — see section 0.1). You speak (or type) a command like *"Hey Nova, open YouTube"* or *"go to WhatsApp, find Rahul and send hello"*, and the assistant understands it, decides which tools to use, and controls your PC to do it.

---

## 0. Read This First — What "Offline" Really Means

Be clear about this boundary, otherwise the project will confuse you later:

| Part | Can be offline? | Notes |
|---|---|---|
| Listening (wake word, speech-to-text) | ✅ Yes | Whisper / Vosk run locally |
| Understanding ("what does the user want?") | ✅ Yes | Local LLM (Ollama / llama.cpp) |
| Deciding & planning steps | ✅ Yes | Local LLM + your own code |
| Opening apps, clicking, typing, files, volume, windows | ✅ Yes | Windows automation libraries |
| Speaking back | ✅ Yes | Piper TTS |
| **The target service itself** (YouTube, WhatsApp message delivery, Gmail) | ❌ No | YouTube must load from the internet. WhatsApp needs internet to actually deliver a message. |

So: **the "brain" is fully offline** (no OpenAI, no Gemini, no cloud). The assistant *controls* apps that may themselves need internet — that is unavoidable and is not an "API" you depend on. Local things (open Notepad, change volume, create a file, open Calculator, take screenshot, shutdown) work with the internet fully unplugged.

### 0.1 The Offline Rule (your definition — this is the law of the project)

> **"Offline" = every calculation, prediction, decision and planning step happens on your PC. No API, no cloud AI, no network-based tool is ever called to *think* or to *build the steps*.**
> Your internet connection may still be used — but **only by the website/app being operated** (YouTube loading, WhatsApp delivering), exactly as if *you* were using your mouse and keyboard.

| Allowed ✅ | Not allowed ❌ |
|---|---|
| Browser loads YouTube using your internet because the assistant opened it | Calling the YouTube Data API to get the "most popular video" |
| Local LLM works out the steps | Sending your command to ChatGPT / Gemini / Claude / any cloud model |
| Local Whisper turns voice into text | Google / Azure / cloud speech recognition |
| Assistant reads the **screen** (OCR / UI Automation) to see the results | Scraping through a paid/third-party scraping API |
| Assistant clicks a video the same way a human would | Any third-party "agent" service or web hook that plans for it |

**Simple test:** unplug the internet. The assistant must still hear you, understand you, and produce the complete plan. Only the final steps that physically need a website (e.g. "play the video") will fail — and they fail *only because the website can't load*, not because the assistant's brain stopped.

**Design consequence:** the assistant must find things (like the "most popular video") by **operating the website like a human** — using URLs, filters and clicking — never by asking a web API.

### 0.2 Worked example: *"Open YouTube and open Code With Harry's most popular video"*

**Who does what:**
| Step | Done by | Network used? |
|---|---|---|
| 1. Hear the sentence | Local Whisper (STT) | No |
| 2. Understand: site = YouTube, channel = *Code With Harry*, goal = *most popular video* | Local LLM + rules | No |
| 3. Build the step list (the "calculation") | Local LLM + planner | No |
| 4. Open browser / YouTube | Windows automation | Browser uses your internet to load the page |
| 5. Find the most popular video | Browser UI: sort by *Popular* | Your internet loads the page — assistant itself calls no API |
| 6. Read the screen and click the first video | UI Automation / OCR / Playwright | Page already loaded |
| 7. Say "Playing it" | Local Piper TTS | No |

**Steps 1–3 (everything the assistant "thinks") work with zero network.** The LLM produces something like:
```json
{"steps":[
  {"tool":"open_app","args":{"name":"youtube"}},
  {"tool":"open_url","args":{"url":"https://www.youtube.com/@CodeWithHarry/videos?view=0&sort=p"}},
  {"tool":"wait_for_page","args":{"text":"Popular"}},
  {"tool":"click_first_video","args":{}}
]}
```
**How "most popular" is found without any API (in order of preference):**
1. **Channel Videos tab, Popular sort** — open the channel's *Videos* tab with the sort set to *Popular* and click the first video. (The URL/sort parameter above should be verified in your browser once; YouTube can change it.)
2. **Search + sort by view count** — search "Code With Harry" and apply the filter *Sort by → View count* (also possible by URL parameter) and click the first video result.
3. **Click the buttons visibly** — if the URL trick stops working, the assistant clicks the *Popular* chip on the page by reading the screen (UI Automation / OCR) — exactly what a human does.
4. **Ask the user** — if nothing works: *"I couldn't sort by popular, shall I open the first result?"*

The channel name ("Code With Harry") is resolved from your **local alias table** (`"harry" → @CodeWithHarry`) or from a local search of the page — never from an online lookup service. Unknown channel → the assistant opens the YouTube search for the name and picks by reading the results on screen.

**The same pattern applies to everything:** *local brain decides → browser/app is operated like a human → your internet only feeds the page.*

---

## 1. What We Are Building (Plain Explanation)

Think of the assistant as a **human assistant sitting at your PC**:

1. **Ears** – listens for its name, then records what you say.
2. **Ear-to-text** – converts your voice to text.
3. **Brain** – reads the text and figures out the intent: *"open_app: youtube"*.
4. **Hands** – executes it: finds the app, opens it, clicks, types.
5. **Eyes** (optional, advanced) – looks at the screen to find buttons/text when no shortcut exists.
6. **Mouth** – says "Done" or "I couldn't find that contact".
7. **Memory** – remembers your contacts, preferences, app locations.

### Your example, step by step
> "Hey Nova, open YouTube"

1. Wake word "Nova" detected.
2. STT → text: `open youtube`.
3. LLM → JSON: `{"action":"open_app","target":"youtube"}`.
4. Tool `open_app` runs this decision tree:
   - Is **YouTube** an installed app? (scan Start Menu / registry / UWP apps) → if yes:
     - Is it **already running**? (psutil / window list) → **bring to front**.
     - Not running → **launch it**.
   - Not installed → **open default browser** at `https://www.youtube.com`.
5. TTS: "Opening YouTube."

### WhatsApp example
> "Open WhatsApp, search Rahul and send hello"

LLM produces a **multi-step plan**:
```json
[
  {"tool":"open_app","args":{"name":"whatsapp"}},
  {"tool":"wait_for_window","args":{"title":"WhatsApp"}},
  {"tool":"ui_click","args":{"target":"Search box"}},
  {"tool":"type_text","args":{"text":"Rahul"}},
  {"tool":"press_key","args":{"key":"enter"}},
  {"tool":"type_text","args":{"text":"hello"}},
  {"tool":"confirm","args":{"msg":"Send 'hello' to Rahul?"}},
  {"tool":"press_key","args":{"key":"enter"}}
]
```

---

## 2. System Architecture

```
┌───────────────────────────────────────────────────────────────┐
│                         USER (voice / text)                   │
└───────────────┬───────────────────────────────────────────────┘
                ▼
        ┌───────────────┐   ┌────────────────┐
        │  Wake Word    │──▶│  Speech-to-Text│   (offline)
        │  openWakeWord │   │  faster-whisper│
        └───────────────┘   └───────┬────────┘
                                    ▼ text
                         ┌─────────────────────┐
                         │   ORCHESTRATOR      │  (your Python core)
                         │  - Intent parser    │
                         │  - Planner          │◀──── Local LLM (Ollama)
                         │  - Safety checker   │
                         │  - Memory manager   │◀──── SQLite / ChromaDB
                         └───────┬─────────────┘
                                 ▼ tool calls (JSON)
        ┌──────────────────────────────────────────────────────┐
        │                  TOOL REGISTRY                       │
        │ App | Browser | Window | Keyboard/Mouse | UI-Auto |  │
        │ Files | System | Media | Messaging | Vision(OCR)     │
        └───────┬──────────────────────────────────┬───────────┘
                ▼                                  ▼
        Windows OS / Apps                   Screen (OCR / VLM)
                ▼
        ┌───────────────┐
        │  Text-to-Speech│  (Piper, offline) → "Done!"
        └───────────────┘
```

**Golden rule of the design:** the LLM never touches your PC directly. It only **outputs a structured plan** (JSON). Your own code validates it and runs the tools. This makes it safe, debuggable, and predictable.

---

## 3. Technology Stack (Everything Offline)

### 3.1 Language & runtime
| Item | Choice | Why |
|---|---|---|
| Language | **Python 3.11** | Best ecosystem for AI + Windows automation |
| Env | `venv` or `uv` | Isolated dependencies |
| OS | Windows 11 (yours) | Uses Windows UI Automation (UIA) |

### 3.2 Wake word (always-listening trigger)
| Option | Offline? | Notes |
|---|---|---|
| **openWakeWord** ✅ recommended | Yes, free, open source | Custom words possible by training |
| Picovoice Porcupine | Needs an access key (online check) | ❌ avoid for strict offline |
| Push-to-talk hotkey (e.g. `Ctrl+Alt+Space`) | Yes | Simplest — build this FIRST |

### 3.3 Speech-to-Text (STT)
| Option | Speed | Accuracy | Notes |
|---|---|---|---|
| **faster-whisper** (`small` / `medium`) ✅ | Fast on GPU, OK on CPU | Excellent, multilingual (Hindi/English) | Best overall |
| whisper.cpp | Fast on CPU | Excellent | C++ alternative |
| Vosk | Very light | Good | For weak PCs, tiny models (50 MB) |

Models are downloaded **once**, then used offline forever.
Extras: **Silero VAD** (voice activity detection — knows when you stopped speaking), **sounddevice** (microphone capture).

### 3.4 The Brain — Local LLM
Runs through **Ollama** (easiest) or **llama.cpp** (more control).

| PC spec | Recommended model |
|---|---|
| 8 GB RAM, no GPU | Qwen2.5-1.5B / Llama-3.2-3B (Q4) |
| 16 GB RAM, no/weak GPU | Qwen2.5-7B-Instruct or Llama-3.1-8B (Q4) — slower |
| GPU with 8 GB+ VRAM | Qwen2.5-7B / 14B (Q4) — fast and smart |
| Vision needed | Qwen2.5-VL / MiniCPM-V / Llama-3.2-Vision (needs strong GPU) |

Tips that make small models reliable:
- Force **JSON output** (Ollama `format: json`, or `llama-cpp` grammar / GBNF).
- Give a **short, strict system prompt** with the tool list and 5–10 examples (few-shot).
- Handle the **most common commands with rules first** (regex/fuzzy), use LLM only for the rest. This is faster and more reliable.

### 3.5 Text-to-Speech (TTS)
| Option | Notes |
|---|---|
| **Piper** ✅ | Fast, natural, fully offline, many voices |
| pyttsx3 (Windows SAPI) | Zero setup, robotic voice — good for testing |
| Coqui XTTS | Better quality, heavy |

### 3.6 PC Control ("the hands") — the most important part
| Library | Purpose |
|---|---|
| `subprocess`, `os.startfile` | Launch exe / files / URI schemes |
| `psutil` | Is the app already running? PIDs, kill process |
| `pywin32` (`win32gui`, `win32con`, `win32process`) | List windows, bring to foreground, minimize/maximize |
| **`pywinauto`** (UIA backend) ✅ | Find and click buttons/textboxes **by name** inside apps — reliable, no pixel guessing |
| `uiautomation` | Alternative UIA library |
| `pyautogui` / `pydirectinput` | Fallback: mouse move/click, keyboard typing, hotkeys |
| `pyperclip` | Clipboard (typing Unicode/Hindi text safely = paste it) |
| `pycaw` | Volume control |
| `screen-brightness-control` | Brightness |
| `webbrowser` | Open default browser |
| `winreg` | Read installed apps / default browser |
| `mss` / `Pillow` | Screenshots |
| `comtypes` / `pywin32` COM | Control Office (Word/Excel/Outlook) directly |

### 3.7 Browser Automation
| Tool | Use |
|---|---|
| `webbrowser` | Just open a URL in the default browser (simple) |
| **Playwright** (Python) | Fully scripted browser control: log in, click, type, scrape. Works with a **persistent profile**, so you stay logged in to WhatsApp Web / Gmail |
| URL deep-links | e.g. `https://www.youtube.com/results?search_query=...` — no clicking needed |

### 3.8 Eyes (Screen Understanding) — Phase 4+
| Tool | Purpose |
|---|---|
| **RapidOCR / PaddleOCR / Tesseract** | Read text on screen + get coordinates → click on it ("click the 'Send' button") |
| **OpenCV template matching** | Find an icon image on screen |
| Local VLM (Qwen2.5-VL) | "Look at the screen and tell me where the search box is" — heavy but most flexible |

Order of preference for controlling an app: **(1) Deep-link / URI → (2) UI Automation → (3) Keyboard shortcuts → (4) OCR click → (5) VLM**. Always use the highest (most reliable) method available.

### 3.9 Memory & Data
| Tool | Use |
|---|---|
| **SQLite** | App index, contacts aliases, command history, settings |
| `rapidfuzz` | Fuzzy match "whats app" → WhatsApp, "rahul sharma" → "Rahul" |
| ChromaDB / `sqlite-vec` + `sentence-transformers` (offline embeddings) | Semantic memory: "that PDF about taxes I opened yesterday" |
| JSON/YAML config | Settings, wake word, model paths |

### 3.10 UI (the assistant's own window)
| Option | Notes |
|---|---|
| **System tray icon** (`pystray`) + small overlay | Always available, minimal |
| **PySide6 (Qt)** | Rich desktop GUI: waveform, chat log, settings |
| Tkinter / CustomTkinter | Simplest |

### 3.11 Packaging & Run
| Tool | Use |
|---|---|
| PyInstaller / Nuitka | Make a `.exe` |
| Windows Task Scheduler / Startup folder | Auto-start with Windows |
| `logging` + `loguru` | Logs for debugging |
| `pytest` | Test each tool |

---

## 4. List of Tools (The Assistant's "Skills")

Each tool = one Python function with a name, JSON schema, and a safety level. The LLM can only call tools on this list.

### 4.1 Application tools
| Tool | What it does | Notes |
|---|---|---|
| `open_app(name)` | The smart launcher (decision tree below) | Core feature |
| `close_app(name)` | Close window / kill process | 🔶 confirm |
| `switch_to_app(name)` | Bring window to front | |
| `list_running_apps()` | Names of open windows | |
| `app_status(name)` | installed? running? | |

**`open_app` decision tree (your requirement):**
```
name → normalize + fuzzy match against App Index
 ├─ Installed?
 │    ├─ YES ─ Running? ── YES → focus window
 │    │                 └─ NO  → launch it
 │    └─ NO  → is it a known website? (youtube, gmail, github…) → open URL in default browser
 │              └─ unknown → open browser search: "<name>"
```
**App Index** (built at install + refreshed periodically, stored in SQLite) is made by scanning:
1. Start Menu shortcuts (`%ProgramData%\Microsoft\Windows\Start Menu\Programs`, user's Start Menu) — `.lnk` files
2. Registry `Uninstall` keys (HKLM + HKCU)
3. Microsoft Store/UWP apps — `Get-StartApps` (PowerShell) → launch via `explorer shell:AppsFolder\<AppUserModelID>`
4. `App Paths` registry key
5. A manual alias table (`"vs code" → code.exe`, `"chrome" → chrome.exe`)

**Website map** (works offline as data): `youtube → youtube.com`, `gmail`, `github`, `whatsapp → web.whatsapp.com`, etc. Unknown → LLM or search URL.

### 4.2 Browser tools
`open_url`, `web_search(query)`, `youtube_search(query)`, `youtube_play(first result)`, `new_tab`, `close_tab`, `go_back`, `scroll`, `read_page_text` (Playwright)

### 4.3 Keyboard & mouse tools
`type_text`, `press_key`, `hotkey(ctrl+c)`, `click(x,y)`, `double_click`, `right_click`, `scroll`, `drag`, `paste_text`

### 4.4 UI Automation tools (smart clicking)
`find_control(window, name/type)`, `click_control`, `set_text(control, text)`, `get_text(control)`, `wait_for_window(title, timeout)`, `wait_for_control`

### 4.5 Vision tools
`screenshot`, `ocr_screen`, `click_text("Send")`, `find_image(template)`, `describe_screen` (VLM)

### 4.6 System tools
`volume_up/down/set/mute`, `brightness`, `lock_pc`, `sleep`, `shutdown/restart` (🔴 confirm), `wifi/bluetooth toggle`, `battery_status`, `cpu_ram_usage`, `empty_recycle_bin`, `screenshot_save`, `do_not_disturb`

### 4.7 File tools
`search_file(name)` (use **Everything** engine/`es.exe` for instant search, or `os.scandir` + index), `open_file`, `open_folder`, `create_file/folder`, `move/copy/rename`, `delete` (🔴 confirm → Recycle Bin via `send2trash`), `read_file`, `summarize_file` (LLM)

### 4.8 Media tools
`play_pause`, `next/prev track` (media keys), `set_volume`, `open_in_vlc`

### 4.9 Messaging / Communication tools
| Tool | Method (best → fallback) |
|---|---|
| `whatsapp_send(contact, msg)` | (1) Desktop app via UI Automation, (2) WhatsApp Web via Playwright persistent profile, (3) `whatsapp://send?phone=…&text=…` deep-link if you have the number |
| `email_send` | Open Outlook/Thunderbird via COM or `mailto:` link; or local SMTP only if you configure your own mail server (that is not a "third-party agent", but needs internet) |
| `call/meeting` | Launch Teams/Zoom/Meet and click Join via UIA |

### 4.10 Productivity tools
`set_timer`, `set_alarm` (local scheduler: APScheduler), `take_note` (append to a local file), `reminders`, `read_clipboard`, `calculator` (Python `eval`-safe/`sympy`), `unit_convert`, `date_time`, `todo_list`

### 4.11 Dictation & text tools
`dictate_mode` (everything you say is typed), `rewrite_selected_text` (copy → LLM → paste), `summarize_clipboard`, `translate` (local LLM or Argos Translate — offline)

### 4.12 Meta tools
`ask_user(question)` (clarify: "Which Rahul?"), `confirm(msg)`, `say(text)`, `wait(seconds)`, `undo_last`, `cancel_all`

### 4.13 Safety levels
| Level | Examples | Behavior |
|---|---|---|
| 🟢 Safe | open app, volume, search | Run immediately |
| 🔶 Medium | send message, close app, type text | Optional "confirm" (configurable) |
| 🔴 Dangerous | delete, shutdown, format, install, send money | **Always** confirm by voice ("say 'yes confirm'") |

---

## 5. Workflow (End-to-End Pipeline)

```
1. IDLE        — mic open, wake-word model running (very low CPU)
2. WAKE        — "Hey Nova" heard → beep → start recording
3. RECORD      — Silero VAD detects end of speech
4. TRANSCRIBE  — faster-whisper → "open whatsapp and send hello to rahul"
5. FAST PATH   — try rule matcher (regex + fuzzy) → if confident, skip LLM
6. LLM PLAN    — else send {text, tool list, context} to local LLM → JSON plan
7. VALIDATE    — check JSON schema, tools exist, args valid, safety level
8. CONFIRM     — if 🔶/🔴 → ask user
9. EXECUTE     — run steps one by one with waits + retries
10. VERIFY     — after each step check result (window appeared? text visible?)
11. RECOVER    — if a step fails: retry → alternate method → ask LLM for new plan → tell the user
12. RESPOND    — TTS summary, log everything, update memory
13. IDLE
```

### Agent loop (for complex tasks)
For multi-step/unknown tasks use a **ReAct-style loop**:
```
Observe (screen/OCR/window list) → Think (LLM) → Act (one tool) → Observe → … → Done
```
Cap at N steps (e.g. 15) so it can never loop forever. Provide an **emergency stop** hotkey (e.g. `Ctrl+Alt+Esc`) that cancels everything immediately.

### Example LLM system prompt (short form)
```
You control a Windows PC. Reply ONLY with JSON: {"steps":[{"tool":..., "args":{...}}]}.
Tools: open_app(name), open_url(url), type_text(text), press_key(key), ...
Rules: Prefer open_app. If an app is not installed, the system opens the browser.
Ask via ask_user if the request is ambiguous. Never invent tools.
Examples:
User: open youtube -> {"steps":[{"tool":"open_app","args":{"name":"youtube"}}]}
...
```

---

## 6. Project Folder Structure

```
Voice-Controlled PC Assistant/
├── PROJECT_DOC.md                 ← this file
├── config.yaml                    ← wake word, model names, hotkeys, safety
├── requirements.txt
├── main.py                        ← entry point
├── assistant/
│   ├── core/
│   │   ├── orchestrator.py        ← main loop
│   │   ├── planner.py             ← LLM → JSON plan
│   │   ├── rules.py               ← fast regex/fuzzy intent matcher
│   │   ├── executor.py            ← run steps, retries, verify
│   │   ├── safety.py              ← permission levels, confirmations
│   │   └── memory.py              ← SQLite + vectors
│   ├── audio/
│   │   ├── wakeword.py
│   │   ├── recorder.py            ← mic + VAD
│   │   ├── stt.py                 ← faster-whisper
│   │   └── tts.py                 ← Piper
│   ├── llm/
│   │   ├── client.py              ← Ollama/llama.cpp wrapper
│   │   └── prompts.py
│   ├── tools/
│   │   ├── registry.py            ← @tool decorator + schemas
│   │   ├── apps.py                ← open_app, app index
│   │   ├── browser.py             ← Playwright + webbrowser
│   │   ├── windows.py             ← pywin32 window mgmt
│   │   ├── input.py               ← keyboard/mouse
│   │   ├── uia.py                 ← pywinauto helpers
│   │   ├── vision.py              ← OCR / template match
│   │   ├── system.py              ← volume, power…
│   │   ├── files.py
│   │   ├── media.py
│   │   └── messaging.py           ← whatsapp, email
│   └── ui/
│       ├── tray.py
│       └── overlay.py
├── data/
│   ├── app_index.db
│   ├── websites.json
│   └── memory.db
├── models/                        ← whisper, piper, wake word, GGUF files
├── logs/
└── tests/
```

### Tool registration pattern (skeleton)
```python
# assistant/tools/registry.py
TOOLS = {}
def tool(name, safety="safe", schema=None):
    def wrap(fn):
        TOOLS[name] = {"fn": fn, "safety": safety, "schema": schema}
        return fn
    return wrap

# assistant/tools/apps.py
@tool("open_app", safety="safe", schema={"name": "str"})
def open_app(name: str) -> dict:
    app = index.find(name)                 # fuzzy match in app index
    if app:
        win = windows.find_by_process(app.exe)
        if win:   windows.focus(win);   return {"ok": True, "action": "focused"}
        launch(app);                    return {"ok": True, "action": "launched"}
    url = websites.get(name)               # known site?
    webbrowser.open(url or f"https://www.google.com/search?q={name}")
    return {"ok": True, "action": "browser"}
```

---

## 7. Hardware Requirements

| Level | CPU | RAM | GPU | Experience |
|---|---|---|---|---|
| Minimum | i5 / Ryzen 5 (4 cores) | 8 GB | none | Vosk + 1.5B–3B LLM, 3–8 s per command |
| Recommended | i7 / Ryzen 7 | 16 GB | any (4 GB VRAM) | Whisper-small + 7B LLM, ~2–4 s |
| Ideal | modern 8+ cores | 32 GB | NVIDIA RTX 8–12 GB+ | Whisper-medium + 14B LLM + vision, ~1 s |

Disk: **15–40 GB** for models. Microphone: any decent headset mic (a good mic improves accuracy more than a bigger model).

> Tell me your PC specs (CPU / RAM / GPU) and I will pick exact models.

---

## 8. Development Roadmap (Build in Phases)

| Phase | Goal | Deliverable | Est. time |
|---|---|---|---|
| **0 – Setup** | Python env, install libs, test mic + speakers | Hello-world audio loop | 1–2 days |
| **1 – Text assistant** | Typed commands → open_app (decision tree) + app index + website map | "open chrome / youtube / notepad" works from keyboard | 1 week |
| **2 – Voice** | Hotkey/wake word + faster-whisper + Piper | Speak commands, hear replies | 1 week |
| **3 – LLM brain** | Ollama + JSON planner + tool registry + safety | Natural sentences, multi-step plans | 1–2 weeks |
| **4 – UI automation** | pywinauto, keyboard/mouse, wait/verify | WhatsApp send, Notepad typing, etc. | 2–3 weeks |
| **5 – Browser automation** | Playwright persistent profile | YouTube search/play, WhatsApp Web, Gmail | 1–2 weeks |
| **6 – Vision** | OCR click-by-text, optional VLM | Works on apps with no UIA support | 2 weeks |
| **7 – Memory & personalization** | Contacts, habits, semantic memory | "message mom" works without a name | 1–2 weeks |
| **8 – Polish** | Tray UI, auto-start, packaging, logging, tests, emergency stop | Installable `.exe` | 2 weeks |

**Start with Phase 1.** It already delivers your first example (open YouTube / app / browser) with no AI at all, and every later phase builds on it.

---

## 9. Hard Problems & How to Solve Them (Honest Limits)

| Problem | Reality | Solution |
|---|---|---|
| Each app is different | No universal "do anything" button | Write **app profiles** (WhatsApp, Spotify, Chrome…) one by one; generic OCR/VLM as fallback |
| UI changes after app updates | Selectors break | Use control **names/AutomationIds** not pixels; keep selectors in config files; add tests |
| Small local LLMs make mistakes | 3B–7B models hallucinate | Rules first, strict JSON/grammar, few-shot, validation, confirmations |
| Speech recognition errors on names | "Rahul" → "Rahool" | Fuzzy match against your contact/app list (`rapidfuzz`); give Whisper an `initial_prompt` with your names |
| WhatsApp Desktop UIA is limited | It's a web-view/UWP app | Prefer WhatsApp Web via Playwright (persistent login) or OCR clicking |
| Sending messages by mistake | Dangerous | Read-back + confirm before send |
| Admin-level windows | Can't be controlled from normal process | Run assistant as admin only if needed |
| Hindi/Hinglish commands | Whisper supports Hindi; small LLMs weaker | Use Qwen2.5 (good multilingual); alias table for Hinglish verbs ("kholo", "chalao") |
| Latency | Chain of STT + LLM + action | Stream audio, keep models loaded in RAM, use fast path, GPU |
| Privacy/security | Assistant can control everything | Allow-list tools, confirmations, no shell tool exposed to the LLM, log all actions |
| Bank/password screens | Never automate | Hard block list |

---

## 10. Security & Safety Checklist
- [ ] LLM can only call **registered tools**; no arbitrary `exec`/`cmd`/PowerShell tool.
- [ ] Every tool has a **safety level**; 🔴 always confirms.
- [ ] **Emergency stop** hotkey kills the running plan.
- [ ] **Max steps** per task and per-step **timeout**.
- [ ] Action **log** (what was heard, planned, executed).
- [ ] Block-list: banking apps, password managers, `format`, registry writes.
- [ ] Deletion goes to the Recycle Bin, never permanent.
- [ ] Wake-word + optional speaker verification so others can't command your PC.

---

## 11. Offline Setup Checklist (How to Get Everything Without Internet Later)

1. **Once, while online:** `pip install` all packages (keep a wheel cache: `pip download -r requirements.txt -d wheels/`).
2. Download models into `models/`:
   - faster-whisper (`small` or `medium`), Silero VAD
   - openWakeWord models
   - Piper voice (`.onnx` + `.json`)
   - LLM GGUF files (via `ollama pull` or Hugging Face)
   - Optional: OCR models (RapidOCR bundles them), sentence-transformer embedding model
3. Install Playwright browsers once: `playwright install chromium`.
4. Install **Ollama** (or llama.cpp) once.
5. After this, **disconnect and test** (airplane mode). Anything that fails is a hidden online dependency → fix it. Set env vars `HF_HUB_OFFLINE=1`, `TRANSFORMERS_OFFLINE=1` to guarantee no downloads.

---

## 12. Suggested `requirements.txt` (starting point)
```
# audio
sounddevice
numpy
faster-whisper
silero-vad
openwakeword
piper-tts
# llm
ollama            # client; the Ollama server is installed separately
# pc control
psutil
pywin32
pywinauto
uiautomation
pyautogui
pyperclip
pycaw
comtypes
screen-brightness-control
send2trash
# browser
playwright
# vision
rapidocr-onnxruntime
opencv-python
mss
pillow
# data
rapidfuzz
pyyaml
apscheduler
loguru
# ui
pystray
PySide6
# test
pytest
```

---

## 13. Example Commands the Finished Product Should Handle

| Say | Result |
|---|---|
| "Open YouTube" | App/site decision tree |
| "Search lo-fi music on YouTube and play the first video" | Deep link + click first result |
| "Open WhatsApp, find Rahul, send hello" | UIA/Playwright flow with confirm |
| "Volume 40 percent" | pycaw |
| "Open Downloads folder" | explorer |
| "Find my resume PDF and open it" | file search + open |
| "Write a note: buy milk" | append to notes file |
| "Take a screenshot" | save to Pictures |
| "Set a timer for 10 minutes" | local scheduler + TTS alert |
| "Summarize the text I copied" | clipboard → local LLM → speak |
| "Close Chrome" | confirm → close |
| "Lock the PC" | `LockWorkStation` |
| "Shutdown in 5 minutes" | 🔴 confirm → `shutdown /s /t 300` |

---

## 14. Next Steps
1. Tell me your **PC specs** (CPU, RAM, GPU) and **language** (English / Hindi / Hinglish).
2. Tell me your **top 10 apps/tasks** (WhatsApp Desktop or Web? Chrome or Edge? Spotify? etc.).
3. Then I start **Phase 0 + Phase 1**: project skeleton, app index builder, and the `open_app` decision tree, runnable from the keyboard — and we layer voice and the LLM on top.

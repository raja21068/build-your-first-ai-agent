# Build your first AI agent

The code from Lesson 1 of **10 AI Lessons** by Dr. Rajesh Kumar.
A small AI agent in Python that runs free on your own computer.

The agent gets a goal: *find flights from Dubai to Istanbul under 300 dollars, with one bag.*
It uses two tools, checks the prices, and gives an answer.

The flight prices are practice data, not live prices. The agent cannot book anything.

## What you need

- [Python](https://www.python.org)
- [Ollama](https://ollama.com), which runs a free AI model on your computer

## Run it

```
ollama pull qwen2.5:7b
pip install -r requirements.txt
cd 2_fixed
python agent.py
```

You can also give it your own goal:

```
python agent.py "Find flights from Dubai to Istanbul under 350 dollars, with one bag."
```

To open it as a web page:

```
streamlit run app.py
```

## The two folders

| Folder | What it shows |
|---|---|
| `1_first_try` | The AI does the maths itself. In our test it said no flight was under 300 dollars, but BlueJet costs 285. |
| `2_fixed` | A tool does the maths. The agent finds BlueJet at 285 dollars. |

**The lesson:** let the AI choose the tool, and let the code do the maths. Always check the answer yourself.

AI answers can change from run to run, so your result may look a little different.

## The files

- `tools.py`: the two tools and the practice prices
- `agent.py`: the loop: goal, decide, use a tool, repeat, stop after 8 steps
- `app.py`: the simple web page (only in `2_fixed`)

More free lessons: https://raja21068.github.io/

# The Complete Data Analysis Learning Guide
### From University Lectures (*Uvod u analizu podataka*) to Modern Industry Mastery (2026 Edition)

> **Course Source:** *Uvod u analizu podataka* — mr. Selena Kurtić, dipl.ing.el. (Lectures 2, 3, 4, 5, 7, 8, 9)  
> **Note on Missing PDFs:** Lectures **1** and **6** were not in the folder. To make sure you have zero gaps in your knowledge, this guide reconstructs and bridges both missing lectures seamlessly into the full roadmap.

---

## Table of Contents

1. [Big-Picture Course Audit: What's Great vs. What's Outdated](#1-big-picture-course-audit-whats-great-vs-whats-outdated)
2. [Week-by-Week Mastery Guide + Modern Updates + Mini-Projects](#2-week-by-week-mastery-guide--modern-updates--mini-projects)
   - [Lecture 1 (Bridged): Foundations, Environment & Data Thinking](#lecture-1-bridged-foundations-environment--data-thinking)
   - [Lecture 2: Python Fundamentals I & Monte Carlo Simulations](#lecture-2-python-fundamentals-i--monte-carlo-simulations)
   - [Lecture 3: Python Fundamentals II & Intro to Visualization](#lecture-3-python-fundamentals-ii--intro-to-visualization)
   - [Lecture 4: Data Import & Export (CSV, Excel & Modern Formats)](#lecture-4-data-import--export-csv-excel--modern-formats)
   - [Lecture 5: EDA, Data Cleaning, Manipulation & Scaling](#lecture-5-eda-data-cleaning-manipulation--scaling)
   - [Lecture 6 (Bridged): Core Pandas DataFrames — Indexing, Filtering, Missing Data & Joins](#lecture-6-bridged-core-pandas-dataframes--indexing-filtering-missing-data--joins)
   - [Lecture 7: Aggregation, Grouping, Pivots & Cross-Tabulation](#lecture-7-aggregation-grouping-pivots--cross-tabulation)
   - [Lecture 8: Data Visualization Mastery (Matplotlib & Seaborn I)](#lecture-8-data-visualization-mastery-matplotlib--seaborn-i)
   - [Lecture 9: Advanced Visualization, Critical Thinking & Simpson's Paradox](#lecture-9-advanced-visualization-critical-thinking--simpsons-paradox)
3. [Essential Industry Pillars Missing from the Syllabus](#3-essential-industry-pillars-missing-from-the-syllabus)
   - [SQL & DuckDB (The Analyst's Superpower)](#31-sql--duckdb-the-analysts-superpower)
   - [Statistics, Probability & A/B Testing](#32-statistics-probability--ab-testing)
   - [Business Logic, KPIs & Product Analytics](#33-business-logic-kpis--product-analytics)
4. [Architecture of Big Data Projects & Writing Clean, Efficient Code](#4-architecture-of-big-data-projects--writing-clean-efficient-code)
5. [The Grand Capstone Project: End-to-End Business Intelligence & Analytics Platform](#5-the-grand-capstone-project-end-to-end-business-intelligence--analytics-platform)
6. [Learning Tips, Tricks & Mental Models](#6-learning-tips-tricks--mental-models)
7. [Make It Fun: Gamified Skill Tree, Detective Challenges & Cool Datasets](#7-make-it-fun-gamified-skill-tree-detective-challenges--cool-datasets)
8. [Quick-Reference Cheat Sheet](#8-quick-reference-cheat-sheet)

---

## 1. Big-Picture Course Audit: What's Great vs. What's Outdated

Your professor's course has **great conceptual bones** — especially Lectures 7, 8, and 9, which are modern, engaging, and teach real analytical thinking (Anscombe's Quartet, Titanic class bias, Simpson's Paradox, and John Snow's cholera map).

However, **Lectures 2, 3, and 5** are translated directly from the **1st Edition (2015)** of Joel Grus's *Data Science from Scratch*, which was written in **Python 2.7** (officially dead since January 1, 2020). And **Lecture 4** includes an Excel library (`xlrd`) that **no longer reads `.xlsx` files**.

### Master "Outdated vs. Modern (2026)" Upgrade Table

| Lecture | What the Slides Show (Outdated) | Modern Industry Standard (2026) | Why It Matters |
| :--- | :--- | :--- | :--- |
| **L2, L3, L5** | `print x`, `from __future__ import division`, `dict.iteritems()`, `xrange`, `lambda (a, b): b` | Python 3.12+: `print(x)`, f-strings (`f"{x}"`), `dict.items()`, `range()`, `lambda pair: pair[1]` | Python 2 syntax causes `SyntaxError` / `AttributeError` in modern Python. |
| **L2, L3** | `open("file.csv", "rb")` with `csv.reader`, bare `except:` | `open("file.csv", "r", newline="", encoding="utf-8")`, specific `except ValueError:` | Binary mode breaks `csv.reader` in Python 3; bare `except:` hides bugs. |
| **L3** | `plt.bar([i + 0.1 ...])` manual offset hacks; `ggplot` Python port | Matplotlib 3.9+ centers bars automatically; `Seaborn`, `Plotly`, `Altair`, `plotnine` | Old offset hacks misalign charts today; `ggplot` for Python is abandoned. |
| **L4** | `xlrd` for `.xlsx`; `pd.DataFrame(pd.read_excel(...))`; CSV/Excel only | `openpyxl` or `calamine` for Excel; **Parquet**, **JSON**, **DuckDB/SQL**, REST APIs | `xlrd >= 2.0` **refuses to open `.xlsx` files**! Parquet is 10–50x faster and preserves data types. |
| **L5** | Pure Python `defaultdict` + loops for stock manipulation & `group_by` | Vectorized **Pandas 2.x/3.x (PyArrow backend)** or **Polars** (`pct_change()`, `groupby()`) | 100x faster, 10x cleaner, and scales to millions of rows. |
| **L7, L8** | `pip install` globally; `plt.tight_layout()` | **`uv`** + `pyproject.toml` virtual environments; `plt.subplots(..., layout="constrained")` | Prevents dependency hell; `constrained` layout handles colorbars & legends better. |
| **L9** | `df["age"].apply(lambda x: ...)` and `sns.boxplot(..., palette="pastel")` without `hue` | Vectorized `np.where()` / `pd.cut()`; pass `hue="day", legend=False` with `palette` | `.apply()` is a slow Python loop; Seaborn 0.14+ deprecates `palette` without `hue`. |
| **All** | Jupyter Notebook only, no Git, no SQL, no testing | **JupyterLab / Marimo**, **Git/GitHub**, **SQL/DuckDB**, **Ruff**, **Pytest + Pandera** | Real jobs expect reproducible, version-controlled, tested pipelines. |

---

## 2. Week-by-Week Mastery Guide + Modern Updates + Mini-Projects

---

### Lecture 1 (Bridged): Foundations, Environment & Data Thinking
*(Reconstructed to fill the missing Lecture 1 PDF)*

#### What You Need to Know
1. **What Is Data Analysis?** Turning raw, messy data into actionable decisions through a repeatable lifecycle:
   `Define Business Question → Collect → Clean → Explore (EDA) → Analyze/Model → Communicate → Act`.
2. **Types of Data:**
   - **Structured** (tables: SQL, CSV, Excel, Parquet) vs. **Semi-structured** (JSON, XML, logs) vs. **Unstructured** (text, images, audio).
   - **Variable Scales:** Nominal (categories like *city*), Ordinal (ordered like *Low/Med/High*), Interval (temperature in °C), Ratio (revenue, age — has a true zero).
3. **Your Modern Local Setup (2026):**
   - **Python 3.12+** managed with **`uv`** (10–100x faster than `pip`/`conda`).
   - **IDE:** VS Code (with Python + Jupyter + Ruff extensions) or PyCharm.
   - **Notebooks:** JupyterLab (classic) and **Marimo** (reactive notebooks that prevent out-of-order cell bugs!).
   - **Version Control:** Git + GitHub from day one.

```bash
# Modern 2026 project setup using uv (no more broken global pip!)
uv init my-data-project
cd my-data-project
uv add pandas numpy matplotlib seaborn plotly openpyxl pyarrow duckdb jupyterlab
uv run jupyter lab
```

#### Mini-Projects (Lecture 1)
1. **Mini-Project 1.1 — Personal Data Audit:** Export 1 month of your own data (e.g., screen time, Spotify history, or personal expenses into a CSV). Classify every column by data type (nominal, ordinal, interval, ratio) and write 5 concrete business/life questions you want that data to answer.
2. **Mini-Project 1.2 — Reproducible Dev Sandbox:** Initialize a Git repo with `uv`, create a `.gitignore` (ignoring `.venv/`, `__pycache__/`, `.ipynb_checkpoints/`), install `pandas` and `seaborn`, and commit a working "Hello Data" notebook that prints dataset shapes of `tips` and `titanic`.

---

### Lecture 2: Python Fundamentals I & Monte Carlo Simulations
*Based on `UuAP - Predavanje 2.pdf` (72 slides)*

#### Core Concepts Covered in the Lecture
- **DataSciencester Case Study:** Representing entities as dicts, building an adjacency list of friendships, computing **Degree Centrality** (number of connections — and noticing its limitation: *Thor* connects two clusters like a bridge, which is *Betweenness Centrality*, not just raw degree!), bucketing salaries by tenure, simple rule-based prediction (paid vs. unpaid accounts), and counting word frequencies in user interests.
- **Python Building Blocks:** Indentation/whitespace, importing modules (`import re`, `as`, `from ... import ...`, never `import *`), arithmetic, first-class functions & lambdas, default & keyword arguments, strings & raw strings (`r"\t"`), exception handling (`try`/`except`).
- **Core Data Structures:**
  - `list` (ordered, mutable, $O(n)$ membership check)
  - `tuple` (immutable, great for returning multiple values & dict keys)
  - `dict` (hash map, $O(1)$ lookup, `.get()`, `collections.defaultdict`)
  - `Counter` (frequency histograms, `.most_common()`)
  - `set` (unique elements, $O(1)$ membership check — crucial for fast lookups vs. lists!)
- **Control Flow & Truthiness:** `if/elif/else`, ternary expressions, `while`, `for`, `break`/`continue`, `None` (`is None`, never `== None`), falsy values (`False, None, [], {}, "", set(), 0, 0.0`), `all()` and `any()`.
- **Monte Carlo Simulation:** Buffon's Needle (estimating $\pi$ via random geometric sampling) and the **Birthday Paradox** (simulated probability vs. a single real classroom sample — teaching **sampling variability**: probability $\neq$ single experiment outcome).

#### Modern Updates (Fixing Outdated Python 2 Code from Lecture 2)
```python
from collections import Counter, defaultdict

# OLD (Python 2 in slides — BROKEN in Python 3):
# from __future__ import division
# sorted(num_friends_by_id, key=lambda (uid, n): n, reverse=True)
# for k, v in d.iteritems(): print k, v

# MODERN (Python 3.12+ with Type Hints & f-strings):
def count_interests(interests: list[tuple[int, str]]) -> Counter[str]:
    """Count normalized words across user interests."""
    return Counter(
        word
        for _, interest in interests
        for word in interest.lower().split()
    )

# Sorting tuples cleanly in Python 3:
num_friends_by_id: list[tuple[int, int]] = [(0, 2), (1, 3), (4, 2)]
ranked = sorted(num_friends_by_id, key=lambda pair: pair[1], reverse=True)

for uid, count in ranked:
    print(f"User {uid}: {count} friends")
```
- **Also learn `pathlib.Path`** instead of raw string paths when reading files like `real_birthdays.txt`:
```python
from pathlib import Path

birthdays = Path("real_birthdays.txt").read_text(encoding="utf-8").splitlines()
unique_birthdays = set(birthdays)
print(f"Total: {len(birthdays)}, Unique: {len(unique_birthdays)}, Duplicates: {len(birthdays) - len(unique_birthdays)}")
```

#### Mini-Projects (Lecture 2)
1. **Mini-Project 2.1 — Social Network "Bridge" Finder:** Extend the DataSciencester network. Write functions to find: (a) "Friends of Friends" (mutual friend recommendations using `Counter`), and (b) users who share the most interests with a given user.
2. **Mini-Project 2.2 — Birthday Paradox & Buffon's Needle Lab:** Run 10,000 Monte Carlo trials for group sizes $n = 5, 10, 15, \dots, 60$. Find the exact $n$ where the probability crosses 50% (23) and 99% (57). Bonus: simulate Buffon's Needle for $10^2, 10^4, 10^6$ throws and measure how the error in $\pi$ shrinks as $1/\sqrt{N}$.
3. **Mini-Project 2.3 — Resume / Job Posting Keyword Analyzer:** Load 5 real Data Analyst job descriptions from `.txt` files, strip punctuation, remove stopwords (using a `set` for $O(1)$ speed!), and use `Counter` to print the top 20 most in-demand skills.

---

### Lecture 3: Python Fundamentals II & Intro to Visualization
*Based on `UuAP - Predavanje 3.pdf` (63 slides)*

#### Core Concepts Covered in the Lecture
- **Sorting:** `.sort()` (in-place) vs. `sorted()` (returns new list), `reverse=True`, custom `key=` functions.
- **Comprehensions:** List, dict, and set comprehensions (including nested `for` clauses and `_` for unused variables).
- **Generators & Iterators:** Lazy evaluation with `yield` and generator expressions `(x for x in ...)` to process huge data streams without blowing up RAM.
- **Randomness:** `random.seed()` for reproducibility, `random.random()`, `randrange()`, `shuffle()`, `choice()`, `sample()` (without replacement) vs. repeated `choice()` (with replacement).
- **Regular Expressions (`re`):** `re.match` (start of string), `re.search` (anywhere), `re.split`, `re.sub`.
- **OOP Basics:** Defining classes (`__init__`, `self`, `__repr__`, methods) — demonstrated by building a custom `Set` class.
- **Functional Tools & Pythonic Idioms:** `functools.partial`, `map`, `filter`, `reduce`, `enumerate()`, `zip()` & unzipping `zip(*pairs)`, `*args` & `**kwargs`.
- **Intro to Visualization (`matplotlib.pyplot`):** Exploratory vs. Communicative charts; Line charts (trends), Bar charts (discrete categories & binned histograms), Scatterplots (paired relationships); **Data Integrity Rules** (never truncate bar chart y-axis away from 0; use `plt.axis("equal")` when comparing comparable variables).

#### Modern Updates (Fixing Outdated Python 2 & Matplotlib 1.x Code from Lecture 3)
1. **Python 3 Fixes:**
   - `range()` is **already lazy** — `xrange` no longer exists.
   - `map()`, `filter()`, and `zip()` return **lazy iterators**, not lists — wrap in `list(...)` only when you actually need to materialize them. (Prefer comprehensions for readability!)
   - `reduce` must be imported: `from functools import reduce`.
   - Use **`dataclasses`** for clean data containers instead of boilerplate `__init__`/`__repr__`:
   ```python
   from dataclasses import dataclass

   @dataclass(frozen=True)
   class Transaction:
       user_id: int
       amount: float
       currency: str = "EUR"
   ```
   - For heavy random simulations in data science, prefer **`numpy.random.default_rng(seed=42)`** over Python's `random` module — it is 50–100x faster and statistically superior.
2. **Matplotlib 3.x Fixes:**
   - **No more `[i + 0.1]` or `[x - 4]` bar shifting!** Modern `ax.bar(movies, num_oscars)` automatically centers bars over category names.
   - **Visualization Ecosystem (2026):** Alongside `matplotlib` and `seaborn`, learn **`plotly.express`** (interactive web charts in 1 line) and **`altair`** (declarative Grammar of Graphics). Skip the old Python `ggplot` port (use `plotnine` if you love R's `ggplot2`).

```python
import matplotlib.pyplot as plt

movies = ["Annie Hall", "Ben-Hur", "Casablanca", "Gandhi", "West Side Story"]
num_oscars = [5, 11, 3, 8, 10]

fig, ax = plt.subplots(figsize=(8, 4.5), layout="constrained")
ax.bar(movies, num_oscars, color="#2a9d8f")
ax.set_ylabel("# of Academy Awards")
ax.set_title("My Favorite Movies")
plt.show()
```

#### Mini-Projects (Lecture 3)
1. **Mini-Project 3.1 — Memory-Safe Log Streamer (Generators + Regex):** Generate a synthetic 500,000-line web server log file. Write a **generator pipeline** (`yield`) with `re` that streams the file line-by-line (never loading all 500k lines into RAM!), extracts HTTP status codes (`200`, `404`, `500`) and response times, and plots a clean bar chart of status code frequencies.
2. **Mini-Project 3.2 — "How to Lie with Charts" Gallery:** Take a small dataset (e.g., monthly company revenue growing from €100k to €104k). Create a 1×2 subplot figure: **Left = Misleading Chart** (truncated y-axis, cherry-picked range), **Right = Honest Chart** (zero baseline, clear annotations). Write a short caption explaining the visual psychology.
3. **Mini-Project 3.3 — OOP Portfolio Simulator:** Create a `@dataclass` or class `Portfolio` supporting `.add_asset()`, `.total_value()`, and `.simulate_returns(days=252, n_sims=1000)` using `numpy.random.default_rng`. Plot 20 simulated price paths on a line chart.

---

### Lecture 4: Data Import & Export (CSV, Excel & Modern Formats)
*Based on `UuAP - Predavanje 4.pdf` (29 slides)*

#### Core Concepts Covered in the Lecture
- **Pandas Excel I/O:** `pd.read_excel("students.xlsx")`, loading specific sheets (`sheet_name=`, `index_col=`), combining multiple sheets with `pd.concat([sheet1, sheet2])`.
- **First-Look Inspection:** `.head()`, `.tail()`, `.shape`, `.sort_values(by=..., ascending=False)`, `.describe()`, individual stats (`.mean()`, `.sum()`, `.min()`, `.max()`).
- **Calculated Columns:** Creating new columns from existing ones (like Excel formulas, but vectorized!).
- **Exporting:** `.to_excel("output.xlsx", index=False)` and `.to_csv("output.csv", index=False)`.
- **Excel-to-CSV Conversion:** 3 methods shown — Pandas, `xlrd` + `csv`, and `openpyxl` + `csv`.

#### Modern Updates (CRITICAL Fixes for Lecture 4!)
1. **Stop Using `xlrd` for `.xlsx`!** Since `xlrd 2.0` (2020), `xlrd` **only supports legacy `.xls`** (Excel 97–2003) and throws an error on `.xlsx`. Use **`openpyxl`** (default in Pandas) or **`calamine`** (`engine="calamine"`, Rust-powered, ~10x faster for huge workbooks!).
2. **Read ALL Excel Sheets Automatically:**
```python
import pandas as pd

# sheet_name=None reads EVERY sheet into a dict: {sheet_name: DataFrame}
sheets = pd.read_excel("students.xlsx", sheet_name=None, engine="openpyxl")

# Combine all sheets and keep track of which sheet each row came from!
df = pd.concat(
    [sheet.assign(source_sheet=name) for name, sheet in sheets.items()],
    ignore_index=True,
)
```
3. **Stop Storing Analytics Data in CSV/Excel Only — Use Parquet!**
   - **CSV** loses data types (dates become strings, leading zeros in ZIP codes vanish like `"01234" → 1234`), is huge on disk, and slow to read.
   - **Apache Parquet (`.parquet`)** is the modern industry standard: columnar, compressed (5–10x smaller), preserves exact dtypes, and reads 10–50x faster.
   ```python
   df.to_parquet("students.parquet", index=False)
   df = pd.read_parquet("students.parquet")
   ```
4. **Always Check `.info()` and `encoding="utf-8"`:** Bosnian/Croatian/Serbian characters (`č, ć, ž, š, đ`) break easily in CSVs if you don't specify `encoding="utf-8-sig"` (especially when opening CSVs in Excel!).

#### Mini-Projects (Lecture 4)
1. **Mini-Project 4.1 — Multi-Sheet Excel Consolidator CLI:** Create a fake Excel workbook with 4 regional sales sheets (`Sarajevo`, `Mostar`, `Tuzla`, `Banja Luka`). Write a Python script that ingests all sheets dynamically (`sheet_name=None`), adds a `region` column, calculates `profit = revenue - cost`, exports a clean `.parquet` file AND a formatted summary `.xlsx` workbook.
2. **Mini-Project 4.2 — CSV vs. Excel vs. Parquet Benchmark:** Generate a 500,000-row DataFrame with ints, floats, strings, and timestamps. Time reading & writing it in `.csv`, `.xlsx`, and `.parquet`, and compare file sizes in MB. You'll never forget why engineers love Parquet!
3. **Mini-Project 4.3 — Live REST API to Parquet Ingestor:** Fetch live JSON data from a free public API (e.g., Open-Meteo weather API or CoinGecko crypto prices) using `urllib`/`httpx`, normalize it into a Pandas DataFrame with `pd.json_normalize()`, and save daily snapshots as Parquet.

---

### Lecture 5: EDA, Data Cleaning, Manipulation & Scaling
*Based on `UuAP - Predavanje 5.pdf` (41 slides)*

#### Core Concepts Covered in the Lecture
- **Exploratory Data Analysis (EDA) First:** Resist jumping straight to modeling!
  - **1D Data:** Summary stats (count, min, max, mean, std) are NOT enough — a Uniform distribution and a Normal distribution can have the **exact same mean (0) and std (58)**, yet look completely different in a histogram!
  - **2D Data:** Two variables with identical 1D distributions can have completely opposite joint distributions ($r = +0.9$ vs. $r = -0.9$) — always scatter-plot them.
  - **Multi-Dimensional Data:** Correlation matrices and pairwise scatter matrices (`plt.subplots(k, k)`).
- **Cleaning & Munging:** Real-world data is dirty (strings where floats belong, `n/a`, impossible dates like `6/20/3014`, missing decimals, extra zeros). Parse safely at ingestion time (`try_or_none`), inspect `None`/null rows, and decide: drop, fix at source, or impute.
- **Data Manipulation (Stock Prices Case Study):** Filtering (`symbol == "AAPL"`), grouping by symbol, calculating day-over-day percent change (`today / yesterday - 1`), finding best/worst trading days, and **compounding percent changes** ($(1 + r_1)(1 + r_2) - 1$, never just adding percentages!).
- **Rescaling:** Distance-based algorithms (KNN, K-Means, PCA, Neural Nets) break when features have different units (e.g., height in inches vs. cm changes who the "nearest neighbor" is!).
- **Dimensionality Reduction (Teaser):** Real underlying dimensions of data may be fewer than raw columns (Principal Component Analysis — PCA).

#### Modern Updates (Turning Lecture 5's 60 Lines of Python 2 into 10 Lines of Modern Pandas)
Lecture 5 is titled *"Rad sa DataFrames (pandas I)"*, yet the code examples use pure Python 2 lists-of-dicts. Here is the **exact same stock analysis** done the modern, vectorized Pandas way:

```python
import pandas as pd
import numpy as np

# 1. Safe ingestion & parsing (handles 'n/a' and bad dates cleanly)
df = pd.read_csv("comma_delimited_stock_prices.csv", names=["date", "symbol", "closing_price"])
df["date"] = pd.to_datetime(df["date"], errors="coerce")
df["closing_price"] = pd.to_numeric(df["closing_price"], errors="coerce")

# 2. Sanity-check impossible dates (catches year 3014!)
bad_rows = df[df["date"].isna() | (df["date"] > pd.Timestamp.today()) | df["closing_price"].isna()]
df = df.drop(bad_rows.index).sort_values(["symbol", "date"])

# 3. Day-over-day percent change per stock (1 vectorized line!)
df["pct_change"] = df.groupby("symbol")["closing_price"].pct_change()

# 4. Best & worst single-day moves
best_day = df.loc[df["pct_change"].idxmax()]
worst_day = df.loc[df["pct_change"].idxmin()]

# 5. Compounded return by calendar month: prod(1 + r) - 1
monthly_return = (
    df.dropna(subset=["pct_change"])
      .assign(month=lambda d: d["date"].dt.month)
      .groupby("month")["pct_change"]
      .apply(lambda s: np.prod(1 + s) - 1)
)
```
- **Modern Scatter Matrix:** Instead of 25 lines of nested `plt.subplots` loops, use `sns.pairplot(df)` or `sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm", center=0)`!
- **Modern Rescaling:** Use `scikit-learn`'s `StandardScaler` ($z = \frac{x - \mu}{\sigma}$) or `MinMaxScaler` ($[0, 1]$) inside a `Pipeline` (never fit a scaler on test data — that causes **data leakage**!).

#### Mini-Projects (Lecture 5)
1. **Mini-Project 5.1 — Dirty Data Detective:** Create (or download) a messy CSV with mixed date formats (`2025-01-05`, `05/01/2025`, `2099-12-31`), currency symbols (`"€1,250.50"`), whitespace (`" AAPL "`), duplicates, and `"N/A"` strings. Build a reusable cleaning function that logs a **Data Quality Report** (how many rows dropped, coerced, or flagged) and outputs a clean Parquet file.
2. **Mini-Project 5.2 — Real Stock Volatility & Monthly Seasonality:** Download 5 years of daily prices for 5 stocks (e.g., AAPL, MSFT, NVDA, BTC-USD, SPY via CSV or `yfinance`). Compute daily returns, compounded monthly returns, rolling 30-day volatility, and a correlation heatmap.
3. **Mini-Project 5.3 — Scaling Sensitivity Experiment:** Generate a synthetic customer dataset (`age` in 18–70, `annual_income` in €15,000–€200,000). Find the 3 nearest neighbors of a sample customer *before* and *after* `StandardScaler` and visualize why unscaled features completely drown out `age`.

---

### Lecture 6 (Bridged): Core Pandas DataFrames — Indexing, Filtering, Missing Data & Joins
*(Reconstructed to fill the missing Lecture 6 PDF — directly referenced by Lecture 7 as prerequisite knowledge)*

#### What You Need to Know
1. **Series vs. DataFrame:** A `Series` is a 1D labeled array (one column); a `DataFrame` is a 2D table of Series sharing an `Index`.
2. **Selection (`loc` vs. `iloc`):**
   - `df.loc[row_labels, col_names]` → **label-based** (inclusive on slices!).
   - `df.iloc[row_idx, col_idx]` → **integer position-based** (exclusive end, like Python lists).
   - Never use chained indexing like `df[df["a"] > 0]["b"] = 1`! Use `df.loc[df["a"] > 0, "b"] = 1`.
3. **Boolean Filtering & `.query()`:**
   ```python
   # Combine conditions with & (and), | (or), ~ (not) — ALWAYS wrap each in parentheses!
   high_value = df[(df["price"] > 50) & (df["country"].isin(["BA", "HR", "DE"]))]

   # Cleaner alternative with .query():
   high_value = df.query("price > 50 and country in ['BA', 'HR', 'DE']")
   ```
4. **Missing Data Strategy (`NaN` / `pd.NA`):**
   - Inspect: `df.isna().sum()`, `df.isna().mean() * 100`.
   - Ask *why* it's missing: MCAR (random), MAR (depends on another column), MNAR (e.g., high earners hiding income).
   - Handle: `.dropna(subset=[...])`, `.fillna(median)`, group-wise imputation (`.transform("median")`), or add a binary indicator column `col_was_missing`!
5. **Combining Tables (`pd.merge` — SQL Joins in Pandas):**
   - `how="inner"` (only matches), `how="left"` (keep all left rows — most common in analytics!), `how="outer"` (keep all), `how="right"`.
   - **Pro tip:** Always pass `validate="many_to_one"` (or `"one_to_one"`) in `pd.merge()`! This catches accidental **row explosions** caused by duplicate join keys before they silently ruin your totals!
6. **String (`.str`) & Datetime (`.dt`) Accessors:**
   - `df["email"].str.lower().str.strip().str.extract(r"@(.+)$")`
   - `df["order_date"].dt.year`, `.dt.day_name()`, `.dt.to_period("M")`.
7. **Method Chaining (The Clean Pandas Style):**
   ```python
   clean_sales = (
       raw_df
       .dropna(subset=["customer_id", "amount"])
       .query("amount > 0")
       .assign(
           order_date=lambda d: pd.to_datetime(d["order_date"]),
           month=lambda d: d["order_date"].dt.to_period("M"),
           net_amount=lambda d: d["amount"] * (1 - d["discount"]),
       )
   )
   ```

#### Mini-Projects (Lecture 6)
1. **Mini-Project 6.1 — E-Commerce Relational Joiner:** Create 3 CSV tables: `orders.csv`, `customers.csv`, and `products.csv`. Join them with `pd.merge(..., validate=...)`, intentionally introduce a duplicate product ID to watch `validate="many_to_one"` save you from a silent revenue-doubling bug, then fix it and compute revenue by customer city.
2. **Mini-Project 6.2 — Missing Data Imputation Showdown:** Take the `titanic` dataset (where ~20% of `age` is missing). Compare 3 imputation strategies: (1) drop rows, (2) fill with global median, (3) fill with median age grouped by `pclass` and `sex`. Check how each strategy shifts the average age and survival statistics.

---

### Lecture 7: Aggregation, Grouping, Pivots & Cross-Tabulation
*Based on `UuAP - Predavanje 7.pdf` (23 slides)*

#### Core Concepts Covered in the Lecture
- **Aggregation:** Turning thousands of raw rows into decision-ready summaries (*revenue by region*, *average exam score by group*).
- **The `groupby()` Mental Model — `Split → Apply → Combine`:**
  1. **Split** DataFrame into subgroups by 1 or more keys (multi-key creates a `MultiIndex`).
  2. **Apply** a function independently to each group.
  3. **Combine** results back into one output structure.
- **Lazy Evaluation:** `df.groupby("day")` computes nothing until you call an aggregation method.
- **Built-in Vectorized Aggregations:** `.sum()`, `.mean()`, `.count()`, `.nunique()`, `.min()`, `.max()`, `.std()`, `.median()`.
- **Named Aggregations (The Professional Way):**
  ```python
  summary = (
      tips.groupby("day", observed=True)
      .agg(
          total_revenue=("total_bill", "sum"),
          avg_tip=("tip", "mean"),
          order_count=("total_bill", "size"),
          bill_range=("total_bill", lambda s: s.max() - s.min()),
      )
      .reset_index()
  )
  ```
- **`.agg()` vs. `.transform()` vs. `.filter()` vs. `.apply()`:**
  - `.agg()` → **Collapses** each group to 1 summary row.
  - `.transform()` → **Broadcasts** the group result back to every original row (same shape/index! Perfect for z-scores, % of group total, or group-median imputation).
  - `.filter()` → **Drops entire groups** that fail a group-level condition (e.g., keep only regions with > 50 orders).
  - `.apply()` → General-purpose fallback when returning a DataFrame; slower, so prefer `.agg()`/`.transform()` whenever possible.
- **Pivot Tables & Cross-Tabulation:**
  - `pd.pivot_table(df, values="tip", index="day", columns="time", aggfunc="mean", margins=True)`
  - `pd.crosstab(df["day"], df["smoker"], normalize="index")` (row-wise percentages for fair comparison across unequal group sizes!).

#### Modern Updates (2026)
- **`observed=True`:** In Pandas 2.x+, when grouping by `category` columns (like `tips["day"]`), always specify `observed=True` to silence warnings and avoid generating empty rows for unused categories.
- **Window Functions:** Beyond `groupby().agg()`, learn `.rolling(window=7).mean()`, `.expanding().sum()`, `.cumsum()`, and `.rank(pct=True)` inside groups (`df.groupby("region")["sales"].rank(ascending=False)`).
- **Scaling Beyond Pandas:** When a `groupby` on 50 million rows gets slow in Pandas, **Polars** or **DuckDB** runs the exact same Split-Apply-Combine across all CPU cores in milliseconds.

#### Mini-Projects (Lecture 7)
1. **Mini-Project 7.1 — Restaurant Revenue & Waiter Tip Optimizer (`tips`):** Using Seaborn's `tips` dataset: (a) build a named-aggregation table by `day` and `time`, (b) use `.transform()` to add `pct_of_day_revenue` and `diff_from_day_avg_tip` to every row, (c) use `.filter()` to keep only days with > 50 tables, and (d) build a normalized `crosstab` of `day` vs. `size`.
2. **Mini-Project 7.2 — RFM Customer Segmentation:** On an e-commerce transactions dataset, use `groupby("customer_id").agg(...)` to calculate **Recency** (days since last purchase), **Frequency** (order count), and **Monetary** (total spend). Bucket customers into VIP, Loyal, At-Risk, and Lost using `pd.qcut()`.

---

### Lecture 8: Data Visualization Mastery (Matplotlib & Seaborn I)
*Based on `UuAP - Predavanje 8.pdf` (35 slides)*

#### Core Concepts Covered in the Lecture
- **Anscombe's Quartet (1973):** 4 datasets with identical mean, variance, correlation, and regression line — completely different when plotted. **Rule #1: Never trust a summary statistic you haven't plotted.**
- **Exploratory vs. Explanatory (Communicative) Visualization:**
  - *Exploratory* (for you): Fast, rough, looking for patterns/anomalies.
  - *Explanatory* (for stakeholders): Clean, labeled, zero cognitive friction, drives a decision.
- **Matplotlib Object-Oriented Anatomy:**
  - `Figure` = the blank canvas/frame.
  - `Axes` = an individual plot inside the Figure (contains `xaxis`, `yaxis`, title, labels, data).
  - Always use the OO style: `fig, ax = plt.subplots(figsize=(8, 5), layout="constrained")` instead of global `plt.*`.
- **The 4 Core Chart Types:** Line (`ax.plot`), Bar (`ax.bar`), Scatter (`ax.scatter`), Histogram (`ax.hist`).
- **Non-Negotiables:** Descriptive title, labeled axes with units, legend when multiple series exist.
- **Subplots & Layouts:** `plt.subplots(rows, cols, sharex=True, sharey=True)`, `figsize=(w, h)`.
- **Seaborn (High-Level Layer on Matplotlib):** Natively speaks Pandas DataFrames (`data=df, x="...", y="...", hue="..."`):
  - `sns.histplot(kde=True)` — distribution + density curve
  - `sns.boxplot()` — 5-number summary + outliers across categories
  - `sns.violinplot()` — full distribution shape + summary
  - `sns.scatterplot(hue=...)` — 3rd dimension via color
  - `sns.barplot()` — mean + 95% confidence interval error bars
  - `sns.heatmap(annot=True, fmt=".2f")` — 2D matrices (correlation or pivot tables)
- **Themes & Palettes:** `sns.set_theme(style="whitegrid")`, `Set2` (categorical), `viridis` (sequential, colorblind-safe), `coolwarm` (diverging around 0).

#### Modern Updates (2026)
- **Use `layout="constrained"`** instead of `plt.tight_layout()` — it handles multi-panel colorbars and suptitles much more reliably.
- **Colorblind Accessibility:** Avoid red-green palettes (`RdYlGn`). Prefer **`viridis`**, **`cividis`**, **`colorblind`**, or **`Okabe-Ito`**.
- **Interactive Visualization (`plotly.express`):** For dashboards and stakeholder exploration, 3 lines of Plotly give you zoom, pan, hover tooltips, and legend toggling:
```python
import plotly.express as px
import seaborn as sns

tips = sns.load_dataset("tips")
fig = px.scatter(
    tips, x="total_bill", y="tip", color="time", size="size",
    hover_data=["day", "smoker"], title="Interactive Tips Explorer"
)
fig.show()
```
- **Storytelling Upgrade:** Replace generic titles like *"Sales by Region"* with **insight-driven titles** like *"West Region Drives 48% of Q4 Revenue Despite Flat Order Count"*, and de-clutter with `sns.despine()`.

#### Mini-Projects (Lecture 8)
1. **Mini-Project 8.1 — Anscombe's Quartet & Datasaurus Dozen Proof:** Load `sns.load_dataset("anscombe")`. Verify numerically that all 4 datasets have the same mean/std/correlation, then plot them in a 2×2 shared-axis grid with regression lines.
2. **Mini-Project 8.2 — 4-Panel Executive Dashboard (`tips`):** Build a single publication-grade `2×2` Matplotlib+Seaborn figure (`figsize=(14, 10)`, `layout="constrained"`): (1) Revenue by day & time barplot, (2) Tip % distribution histplot+KDE, (3) Total bill vs. tip scatter colored by smoker, (4) Pivot-table heatmap of average tip by day & time. Export at `dpi=300`.
3. **Mini-Project 8.3 — Static-to-Interactive Upgrade:** Recreate your favorite chart from Mini-Project 8.2 in **Plotly Express** and save it as a standalone `.html` file (`fig.write_html("report.html")`) that anyone can open in a browser without Python!

---

### Lecture 9: Advanced Visualization, Critical Thinking & Simpson's Paradox
*Based on `UuAP - Predavanje 9.pdf` (36 slides)*

#### Core Concepts Covered in the Lecture
- **Visualization as a Thinking Tool:** John Tukey's principle — the greatest value of a picture is forcing us to notice what we *never expected to see*.
- **John Snow's 1854 Cholera Map:** Plotting deaths spatially revealed the Broad Street water pump before germ theory existed. **Good analysis changes real-world decisions.**
- **Hypothesis-First Analysis:** Always write down your prediction *before* running a single line of code (prevents hindsight bias!).
- **Case Study 1 — Titanic:** "Women and children first" was only half the story. Adding `hue="sex"` and slicing by `pclass` revealed structural inequality: 1st-class women (~97%) vs. 3rd-class women (~50%), and 3rd-class children (~34%) survived at a *lower* rate than 1st-class adult men (~37%).
- **Case Study 2 — Restaurant Tips:** `sns.lmplot` + reference line (`ax.axhline(15, ...)`) showed that while dollar tips rise with bill size, **tip percentage drops on larger bills**, and variance is huge.
- **Simpson's Paradox (The Most Dangerous Statistical Illusion):** A trend appearing in aggregated data **reverses** when split by a hidden **confounding variable**.
  - *UC Berkeley 1973 Admissions:* Overall 44% men vs. 35% women admitted (looks like bias). Split by department A–F: women were admitted at equal or *higher* rates in 4 of 6 departments! The hidden confounder was *department competitiveness* — women applied disproportionately to departments with 6–34% acceptance rates.
  - **Core Truth:** *"Data never speaks for itself. Someone always chooses how to slice it — and that choice determines which story gets told."*

#### Modern Updates (Fixing Minor Seaborn/Pandas Anti-Patterns in Lecture 9)
```python
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

titanic = sns.load_dataset("titanic")

# OLD (slow row-wise .apply(lambda ...)):
# titanic["age_group"] = titanic["age"].apply(lambda x: "Child" if x < 16 else ...)

# MODERN (vectorized np.select — 50x faster on large datasets!):
titanic["age_group"] = np.select(
    [titanic["age"] < 16, titanic["age"] >= 16],
    ["Child (<16)", "Adult (16+)"],
    default=None,
)

# MODERN Seaborn 0.14+ boxplot (pass hue= to avoid FutureWarning with palette):
tips = sns.load_dataset("tips").assign(tip_pct=lambda d: d["tip"] / d["total_bill"] * 100)
fig, ax = plt.subplots(figsize=(8, 5), layout="constrained")
sns.boxplot(data=tips, x="day", y="tip_pct", hue="day", palette="pastel", legend=False, ax=ax)
ax.axhline(15, color="#e63946", linestyle="--", label="15% Standard")
ax.set_title("Tip Percentage by Day — Median Hovers Near 16% With High Variance")
ax.legend()
sns.despine()
plt.show()
```

#### Mini-Projects (Lecture 9)
1. **Mini-Project 9.1 — Simpson's Paradox Simulator & Detector:** Recreate the UC Berkeley 1973 dataset in Pandas. Compute overall acceptance rates, then department-level acceptance rates, and plot both side-by-side so the reversal is visually unmistakable. Then invent a business example (e.g., two marketing channels or two hospitals) that exhibits Simpson's Paradox.
2. **Mini-Project 9.2 — Titanic Deep-Dive Hypothesis Testing:** Test 3 hypotheses *before* plotting: (a) Did traveling alone vs. with family (`sibsp + parch`) help or hurt survival? (b) Did embarkation port (`embark_town`) matter, or is it confounded by `pclass`? (c) Did ticket `fare` predict survival *within* the same class?
3. **Mini-Project 9.3 — Executive Memo Challenge:** Write a 1-page non-technical memo (max 3 charts, zero code) explaining a surprising finding from `penguins` or `titanic` to a busy CEO. Every chart must have a takeaway title and a clear "So What?" recommendation.

---

## 3. Essential Industry Pillars Missing from the Syllabus

Your university course teaches Python, Pandas, and Visualization very well. To be **job-ready as a Data Analyst**, you must connect those technical tools to three real-world pillars: **SQL**, **Statistics**, and **Business Logic**.

---

### 3.1 SQL & DuckDB (The Analyst's Superpower)
In 90% of real companies, data does **not** start in a CSV on your laptop — it lives in a database (PostgreSQL, BigQuery, Snowflake, Databricks, SQLite). **SQL is non-negotiable.**

#### Must-Know SQL Concepts (in order of mastery)
1. **Filtering & Sorting:** `SELECT`, `FROM`, `WHERE`, `ORDER BY`, `LIMIT`, `DISTINCT`.
2. **Aggregations:** `GROUP BY`, `HAVING` (filters *after* grouping, just like Pandas `.filter()`!), `COUNT(*)`, `COUNT(DISTINCT user_id)`, `SUM`, `AVG`.
3. **Joins:** `INNER JOIN`, `LEFT JOIN` (most common), `FULL OUTER JOIN`. Always watch for duplicate keys!
4. **CTEs (`WITH` clauses):** Break ugly nested subqueries into clean, readable step-by-step blocks.
5. **Window Functions (Senior-level separator!):** `ROW_NUMBER()`, `RANK()`, `LAG()`, `LEAD()`, `SUM(...) OVER (PARTITION BY ... ORDER BY ...)` — the SQL equivalent of Pandas `.transform()`, `.shift()`, and `.rolling()`.

#### Modern 2026 Superpower: **DuckDB**
You can run blazing-fast SQL **directly on local CSV, Parquet, or Pandas DataFrames** inside Python with zero database server setup:

```python
import duckdb

# Query a Parquet file directly with SQL and return a Pandas DataFrame!
result = duckdb.sql("""
    WITH monthly_sales AS (
        SELECT
            DATE_TRUNC('month', order_date) AS month,
            region,
            SUM(revenue) AS total_revenue
        FROM 'data/silver/orders.parquet'
        WHERE status = 'completed'
        GROUP BY 1, 2
    )
    SELECT
        month,
        region,
        total_revenue,
        LAG(total_revenue) OVER (PARTITION BY region ORDER BY month) AS prev_month_rev,
        ROUND(
            (total_revenue / LAG(total_revenue) OVER (PARTITION BY region ORDER BY month) - 1) * 100, 2
        ) AS mom_growth_pct
    FROM monthly_sales
    ORDER BY region, month
""").df()
```

---

### 3.2 Statistics, Probability & A/B Testing
Data analysis without statistics is just guessing with prettier charts.

| Concept | Plain-English Meaning | When You Use It |
| :--- | :--- | :--- |
| **Mean vs. Median** | Mean is pulled by outliers (e.g., Bill Gates walks into a café); Median is the true middle. | Always report **Median + IQR** for skewed data (salaries, house prices, order values). |
| **Standard Deviation vs. IQR** | How spread out data is. IQR ($Q_3 - Q_1$) is robust to outliers. | Outlier detection: values outside $[Q_1 - 1.5\cdot\text{IQR},\; Q_3 + 1.5\cdot\text{IQR}]$. |
| **Correlation vs. Causation** | Ice cream sales and drownings correlate — both are caused by **summer heat** (a confounder!). | Never say "X *causes* Y" from observational data alone. |
| **Confidence Interval (95% CI)** | Range of plausible values for the true population metric (shown by Seaborn's `barplot` error bars!). | If two bars' 95% CIs heavily overlap, the difference might just be random noise. |
| **A/B Testing & p-value** | Randomly split users into Control (A) vs. Variant (B). `p < 0.05` means the observed difference is unlikely due to chance alone. | Testing a new checkout button, pricing page, or email subject line. |
| **Statistical vs. Practical Significance** | With 10 million users, a +0.01% click increase can be "statistically significant" ($p < 0.001$) yet worth €0 in business value. | Always report **effect size** (lift in € or %) alongside p-value! |

---

### 3.3 Business Logic, KPIs & Product Analytics
Companies don't pay you to write `df.groupby()` — they pay you to **increase revenue, cut costs, or reduce risk**. Learn to translate vague executive questions into sharp metrics:

1. **Metric Hierarchy (North Star & Guardrails):**
   - **North Star Metric:** One core metric capturing customer value (e.g., Spotify: *Time Spent Listening*; Airbnb: *Nights Booked*).
   - **Input Metrics:** Levers teams can actually move (acquisition, activation, retention).
   - **Guardrail Metrics:** Things you must NOT break while optimizing (e.g., increasing ads boosts short-term revenue, but watch *churn rate* and *app crashes*!).
2. **Essential Business Metrics Every Analyst Must Know:**
   - **Conversion Rate:** $\frac{\text{Users who completed step}}{\text{Users who entered step}} \times 100\%$
   - **AOV (Average Order Value):** $\frac{\text{Total Revenue}}{\text{Number of Orders}}$
   - **Retention Rate & Churn Rate:** % of customers who come back next month vs. % who leave.
   - **CAC (Customer Acquisition Cost):** $\frac{\text{Marketing + Sales Spend}}{\text{New Customers Acquired}}$
   - **LTV (Customer Lifetime Value):** Average net profit a customer generates over their entire relationship. Healthy SaaS/E-commerce rule of thumb: **$\text{LTV} / \text{CAC} \ge 3$**.
3. **The 3 Classic Analytical Frameworks:**
   - **Funnel Analysis:** Where do users drop off? (`Visit → View Product → Add to Cart → Checkout → Paid`). Fixing the biggest drop-off yields the highest ROI.
   - **Cohort Analysis:** Group users by their *signup month* and track their retention over Month 0, 1, 2, 3… (visualized as a Seaborn **heatmap**!). Reveals whether product changes actually improved retention for newer users.
   - **Segmentation (RFM / Pareto 80-20):** Often 20% of customers generate 80% of revenue. Never analyze "the average user" — segment by channel, plan, region, or tenure (remember Simpson's Paradox!).
4. **The "So What?" Test:** Before presenting ANY chart, answer:
   - **What happened?** (Descriptive)
   - **Why did it happen?** (Diagnostic — slice by segments!)
   - **What should we do on Monday morning?** (Prescriptive recommendation + estimated € impact)

---

## 4. Architecture of Big Data Projects & Writing Clean, Efficient Code

Students usually write everything in one giant `Untitled14.ipynb` notebook with 120 cells executed out of order. **That breaks immediately in real projects.** Here is how professional data teams architect large, maintainable analytics projects.

### 4.1 The Medallion Data Architecture (Bronze → Silver → Gold)
Never overwrite your raw data! Structure your data flow into 3 clear layers:

```mermaid
flowchart LR
    RAW["External Sources<br/>(CSV, Excel, APIs, SQL DB)"] --> B["Bronze Layer<br/>data/raw/<br/>Immutable original files"]
    B -->|Clean, cast types,<br/>deduplicate, validate| S["Silver Layer<br/>data/processed/<br/>Clean Parquet tables"]
    S -->|Join, aggregate,<br/>business KPIs| G["Gold Layer<br/>data/mart/<br/>Analytics-ready tables"]
    G --> NB["Notebooks<br/>Exploratory Analysis"]
    G --> DASH["Dashboard / App<br/>Streamlit / Plotly"]
    G --> REP["Executive Report<br/>PDF / Slides"]
```

- **Bronze (`data/raw/`):** Untouched, read-only copies of original files. If a bug happens in your cleaning script, you can always re-run from Bronze!
- **Silver (`data/processed/`):** Cleaned, standardized column names (`snake_case`), proper data types (dates, ints, categories), deduplicated, validated, saved as **Parquet**.
- **Gold (`data/mart/`):** Aggregated business tables (`monthly_revenue_by_region.parquet`, `customer_rfm.parquet`) that power dashboards and reports.

---

### 4.2 Production Folder Structure (Cookiecutter Data Science Style)
```text
my-analytics-project/
├── pyproject.toml          # Dependencies & tool configs (managed by uv)
├── uv.lock                 # Exact locked versions for 100% reproducibility
├── .gitignore              # Ignore .venv/, data/raw/*.csv, .env, __pycache__/
├── .env.example            # Template for API keys / DB URLs (NEVER commit real .env!)
├── README.md               # Project goal, setup instructions, key findings
├── config/
│   └── settings.yaml       # Thresholds, file paths, business constants (no magic numbers!)
├── data/
│   ├── raw/                # Bronze: immutable original data (not committed to Git)
│   ├── processed/          # Silver: cleaned Parquet files
│   └── mart/               # Gold: business KPI tables
├── notebooks/              # Numbered, narrative exploration ONLY
│   ├── 01_eda_orders.ipynb
│   ├── 02_simpsons_check.ipynb
│   └── 03_executive_charts.ipynb
├── src/                    # Reusable, tested, clean Python package!
│   └── analytics/
│       ├── __init__.py
│       ├── io.py           # Loading Excel/CSV/API/SQL & saving Parquet
│       ├── cleaning.py     # Pure cleaning functions (type casting, outlier flags)
│       ├── metrics.py      # Business logic (LTV, cohort retention, RFM, growth)
│       └── viz.py          # Reusable themed Matplotlib/Seaborn/Plotly plotters
├── app/
│   └── dashboard.py        # Interactive Streamlit app importing from src/analytics/
├── tests/                  # Automated tests (pytest + pandera schemas)
│   ├── test_cleaning.py
│   └── test_metrics.py
└── reports/
    └── figures/            # High-DPI exported charts (PNG/SVG) for presentations
```

**Golden Rule of Notebooks vs. `src/`:**
> **Explore** in `notebooks/`, **productionize** in `src/`. The moment you copy-paste a function between two notebooks, move it into `src/analytics/` and import it (`from analytics.cleaning import clean_orders`).

---

### 4.3 Writing Clean, Readable, Maintainable Code

1. **Pure Functions & Single Responsibility:** Each function should do **one** job, take inputs explicitly, and return outputs without mutating global variables.
2. **Type Hints & Docstrings:** Help your future self (and your IDE autocomplete) know what goes in and out.
3. **No Magic Numbers:** Put business constants (e.g., `VIP_SPEND_THRESHOLD = 500`, `TAX_RATE = 0.17`) in `config/settings.yaml` or uppercase constants at the top.
4. **Auto-Format & Lint with `Ruff`:** Run `uvx ruff check --fix . && uvx ruff format .` — it automatically enforces PEP 8 style, catches unused imports, and flags bugs in milliseconds.
5. **Validate Data Contracts with `Pandera` (or Assertions):**
   Never assume tomorrow's CSV has the same columns or positive prices!
   ```python
   import pandera.pandas as pa

   order_schema = pa.DataFrameSchema({
       "order_id": pa.Column(int, unique=True, nullable=False),
       "amount": pa.Column(float, pa.Check.greater_than(0)),
       "order_date": pa.Column("datetime64[ns]", pa.Check.less_than_or_equal_to(pd.Timestamp.today())),
       "status": pa.Column(str, pa.Check.isin(["completed", "refunded", "cancelled"])),
   })

   # Fails loudly and immediately if bad data (like year 3014 or negative price) sneaks in!
   validated_df = order_schema.validate(df)
   ```
6. **Unit-Test Your Business Logic with `pytest`:**
   ```python
   # tests/test_metrics.py
   import pandas as pd
   from analytics.metrics import calculate_tip_pct

   def test_calculate_tip_pct():
       df = pd.DataFrame({"total_bill": [100.0, 50.0], "tip": [15.0, 10.0]})
       result = calculate_tip_pct(df)
       assert list(result) == [15.0, 20.0]
   ```

---

### 4.4 Writing Efficient, Fast Data Code (Speed & Memory)

| Slow Anti-Pattern ❌ | Fast Vectorized Pattern ✅ | Typical Speedup |
| :--- | :--- | :--- |
| `for i, row in df.iterrows(): ...` | Vectorized column ops: `df["a"] * df["b"]` | **50× – 500× faster** |
| `df["col"].apply(lambda x: ...)` | `np.where()`, `np.select()`, `pd.cut()`, `.str.*` | **10× – 100× faster** |
| `if x in huge_list:` inside a loop | Convert once: `huge_set = set(huge_list)` ($O(1)$) | **1,000× faster** |
| Reading huge `.csv` / `.xlsx` repeatedly | Convert once to `.parquet`, read `.parquet` | **10× – 50× faster** |
| Storing repeated strings as `object` | Cast to `category` or `string[pyarrow]` dtype | **5× – 10× less RAM** |
| Loading 10 GB CSV into Pandas | Stream with **DuckDB** or **Polars LazyFrame** (`pl.scan_parquet()`) | Handles data > RAM |

---

## 5. The Grand Capstone Project: End-to-End Business Intelligence & Analytics Platform

This single capstone project ties together **every single skill** from Lectures 1–9, SQL/DuckDB, Statistics, Business Logic, and Production Architecture. Build this and put it on your GitHub — it is a **portfolio-grade project** that will stand out in job interviews.

### Project Title: **BalkanShop Analytics — E-Commerce Revenue, Retention & Risk Intelligence Platform**

#### The Business Scenario
You are the Lead Data Analyst for **BalkanShop**, a fast-growing online retailer operating across 4 countries (Bosnia & Herzegovina, Croatia, Serbia, Slovenia). The CEO comes to you with 4 urgent questions:
1. *"Our overall conversion rate dropped 4% this quarter — is our new website design failing?"* *(Spoiler: You will check for **Simpson's Paradox** across mobile vs. desktop traffic!)*
2. *"Which customer segments drive 80% of our profit, and who is about to churn?"*
3. *"What is our realistic Q1 revenue forecast, including worst-case and best-case risk?"*
4. *"Can you give leadership a clean, interactive dashboard and a 1-page decision memo?"*

#### Architecture & Phase-by-Phase Blueprint

- **Phase 1 — Project Setup & Synthetic/Real Data Ingestion (Lectures 1, 4, Architecture):**
  - Use the full `src/` + `data/{raw,processed,mart}` + `notebooks/` + `tests/` structure managed by `uv`.
  - Ingest **3 messy sources**:
    1. Multi-sheet Excel workbook (`orders_2025.xlsx`, one sheet per country) using `openpyxl`/`calamine`.
    2. Messy CSV (`customers.csv` with dirty emails, whitespace, duplicates, missing ages, Bosnian UTF-8 characters `čćžšđ`, and an impossible date like `2099-01-01`).
    3. JSON file or live REST API (`exchange_rates.json` / `products.json`) to normalize currencies into EUR.
  - Save untouched files in `data/raw/` (Bronze).

- **Phase 2 — Cleaning, Validation & Silver Layer (Lectures 2, 3, 5, 6):**
  - Write clean, typed, unit-tested functions in `src/analytics/cleaning.py` (using regex for email domain extraction, `pd.to_datetime(..., errors="coerce")`, vectorized `np.select` for categories, `pd.merge(..., validate="many_to_one")`).
  - Enforce a `Pandera` schema that logs a **Data Quality Report** (rows dropped, nulls imputed, outliers flagged).
  - Save clean tables to `data/processed/*.parquet` (Silver).

- **Phase 3 — SQL/DuckDB & Pandas Aggregation / Gold Layer (Lectures 6, 7, Section 3.1 & 3.3):**
  - Use **DuckDB** SQL (with CTEs + Window Functions `LAG`, `RANK`) to build `monthly_kpi_mart.parquet` (Revenue, Orders, AOV, MoM Growth %).
  - Use **Pandas `groupby().agg()` / `.transform()` / `pivot_table()`** in `src/analytics/metrics.py` to build:
    - **Cohort Retention Matrix** (Signup Month × Months Since Signup).
    - **RFM Customer Segments** (VIP, Loyal, At-Risk, Hibernating).
    - **Funnel Drop-off Table** (`Visit → Product → Cart → Purchase`).

- **Phase 4 — Statistical Audit & Simpson's Paradox Investigation (Lectures 2, 5, 8, 9, Section 3.2):**
  - **Simpson's Paradox Check:** Compare overall conversion rate (Old Site vs. New Site) vs. segmented by `device` (`Mobile` vs. `Desktop`). Discover whether a surge in lower-converting mobile ad traffic masked an actual improvement on *both* devices!
  - **A/B Test Significance:** Compute 95% confidence intervals and a two-proportion z-test (`scipy.stats`) on the conversion lift.
  - **Monte Carlo Revenue Forecast (Lecture 2 callback!):** Run 10,000 simulations in NumPy (`default_rng`) modeling uncertainty in traffic, conversion rate, and AOV to produce a **P10 (pessimistic), P50 (expected), and P90 (optimistic)** Q1 revenue distribution.

- **Phase 5 — Storytelling Visuals, Interactive Dashboard & Executive Memo (Lectures 3, 8, 9):**
  - Export 4 publication-quality Matplotlib/Seaborn figures to `reports/figures/` (Cohort Heatmap, Simpson's Paradox Side-by-Side Barplot, RFM Scatter/Boxplot, Monte Carlo Fan Chart).
  - Build a 1-file **Streamlit + Plotly** interactive dashboard (`app/dashboard.py`) with country/date filters.
  - Write `reports/executive_memo.md`: max 1 page, takeaway headlines, 3 concrete Monday-morning business recommendations with estimated EUR impact.

- **Definition of Done (Portfolio Checklist):**
  - [ ] `uv run pytest` passes 100% of cleaning & metric tests.
  - [ ] `uvx ruff check .` reports 0 errors.
  - [ ] Running one pipeline script (`uv run python -m analytics.pipeline`) rebuilds Silver & Gold from Bronze automatically.
  - [ ] Clean `README.md` with screenshots of your dashboard & key insights pushed to GitHub.

---

## 6. Learning Tips, Tricks & Mental Models

1. **Escape "Tutorial Hell" with the 30 / 70 Rule:** Spend **30%** of your time reading slides/docs and **70%** writing code on *messy datasets you actually care about*. Typing out someone else's code feels productive; struggling to answer your *own* question is what actually wires your brain.
2. **The Feynman Technique for Data:** After each lecture, open a blank markdown cell and explain the concept (e.g., *`.agg()` vs. `.transform()`* or *Simpson's Paradox*) in 3 sentences as if explaining to a non-technical friend. If you get stuck, you found your exact knowledge gap.
3. **Predict Before You Run (Lecture 9 Habit!):** Before running any `.groupby()` or chart, guess the shape and answer out loud (*"I expect ~4 rows and Saturday to be highest"*). When the output surprises you, you either discovered a **huge insight** or caught a **bug**.
4. **Master the 5-Line "First Look" Ritual:** Whenever you load ANY new dataset, immediately run:
   ```python
   df.shape                 # How big?
   df.head(5)               # What do rows look like?
   df.info()                # Data types & non-null counts?
   df.isna().mean() * 100   # % missing per column?
   df.describe(include="all") # Ranges, weird negatives, impossible dates (year 3014!)?
   ```
5. **How to Read Python Error Tracebacks Like a Pro:**
   - **Read from the BOTTOM up!** The very last line tells you *what* broke (`KeyError: 'price'`, `TypeError`, `ValueError`).
   - Look for the **first line in the traceback that points to YOUR file** (ignore deep internal Pandas/Matplotlib library files at first).
   - Print `.shape`, `.columns`, and `.dtypes` right before the failing line — 80% of data bugs are mismatched column names, wrong dtypes (strings instead of floats), or unexpected `NaN` values.
6. **Build a "Bug Journal":** Keep a small `mistakes_log.md`. Every time a bug takes > 15 minutes to solve (e.g., forgetting `encoding="utf-8"` or parentheses in `(df.a > 1) & (df.b < 5)`), write a 2-line entry. You will never lose an hour to the same bug twice.

---

## 7. Make It Fun: Gamified Skill Tree, Detective Challenges & Cool Datasets

Learning data analysis shouldn't feel like memorizing textbook syntax. Turn it into a game!

### 7.1 Your Gamified XP Skill Tree (Track Your Progress!)
Check off milestones as you complete them — aim for **Level 5: Full-Stack Data Analyst**!

- **Level 1 — Python Explorer (Lectures 1–3)** `[0 / 300 XP]`
  - [ ] Set up `uv` + Git repo (+50 XP)
  - [ ] Complete 2 mini-projects from Lectures 2–3 (+150 XP)
  - [ ] Spot and fix 5 Python 2 snippets into clean Python 3 (+100 XP)
- **Level 2 — Data Wrangler (Lectures 4–6)** `[0 / 400 XP]`
  - [ ] Ingest Excel + CSV + JSON and export to Parquet (+100 XP)
  - [ ] Build a zero-loop vectorized Pandas cleaning pipeline (+150 XP)
  - [ ] Catch a join explosion with `validate="many_to_one"` (+150 XP)
- **Level 3 — Visual Storyteller (Lectures 7–9)** `[0 / 400 XP]`
  - [ ] Master `.agg()`, `.transform()`, `.filter()`, `pivot_table`, `crosstab` (+150 XP)
  - [ ] Build a 2×2 publication-grade Seaborn dashboard + 1 interactive Plotly chart (+150 XP)
  - [ ] Write a 1-page CEO memo exposing a Simpson's Paradox (+100 XP)
- **Level 4 — Business & SQL Strategist (Section 3)** `[0 / 400 XP]`
  - [ ] Write a DuckDB SQL query using a CTE + `LAG()` window function (+150 XP)
  - [ ] Compute Cohort Retention, RFM, and an A/B test p-value (+250 XP)
- **Level 5 — Production Analyst (Sections 4–5)** `[0 / 500 XP]`
  - [ ] Ship the **BalkanShop Capstone Project** with `src/`, `Pandera`, `pytest`, `Ruff`, and a live Streamlit dashboard on GitHub (+500 XP)

---

### 7.2 Fun "Data Detective" Mystery Challenges
Try these bite-sized weekend challenges to sharpen your instincts:
1. **The Spotify Wrapped Challenge:** Request your personal Spotify streaming history JSON (or use a public Kaggle Spotify dataset). Discover: *What hour of the day do I listen to the saddest/highest-energy music? Which artist did I binge and suddenly abandon?*
2. **The Gaming / Steam Economy Detective:** Analyze Steam game reviews & prices. Does higher price correlate with better review scores, or do indie games (< €15) outperform AAA (€70) games? Watch for **survivorship bias**!
3. **Football / NBA Moneyball:** Grab free football match data (`FBref` / Kaggle Premier League / Champions League) or NBA stats. Test a hot take (*"Does home-field advantage still matter after 2020?"* or *"Which team overperforms its Expected Goals (xG)?"*).
4. **Local Balkan Open Data:** Analyze air quality (`PM2.5` in Sarajevo/Tuzla/Zenica across seasons using Open-Meteo / AQICN API) or Eurostat GDP/inflation/housing trends across the Balkans vs. EU average!

---

### 7.3 Suggested 10-Week Study Roadmap
| Weeks | Focus | Deliverable |
| :--- | :--- | :--- |
| **Weeks 1–2** | Lectures 1, 2, 3 (Modern Python 3, `uv`, Git, Monte Carlo, basic plots) | 4–6 Mini-Projects pushed to GitHub |
| **Weeks 3–4** | Lectures 4, 5, 6 (Excel/Parquet/APIs, Cleaning, Core Pandas, Joins) | Reusable Cleaning Template + Mini-Projects |
| **Weeks 5–6** | Lectures 7, 8, 9 (GroupBy, Pivots, Seaborn, Storytelling, Simpson's Paradox) | Executive 2×2 Dashboard + CEO Memo |
| **Weeks 7–8** | Section 3 (SQL/DuckDB, Stats & A/B Testing, Business KPIs) | SQL Portfolio Queries + Cohort/RFM Script |
| **Weeks 9–10** | Sections 4–5 (Clean Architecture + **BalkanShop Capstone Project**) | Full GitHub Portfolio Project + Streamlit App |

---

## 8. Quick-Reference Cheat Sheet

### Choosing the Right Chart (Fast Decision Guide)
| What You Want to Show | Best Chart | Seaborn / Matplotlib Call |
| :--- | :--- | :--- |
| **Trend over time** | Line chart | `sns.lineplot(data=df, x="date", y="val", hue="grp")` |
| **Compare categories** | Bar chart (start y at 0!) | `sns.barplot(data=df, x="cat", y="val")` |
| **Distribution of 1 numeric variable** | Histogram + KDE | `sns.histplot(data=df, x="val", kde=True)` |
| **Distributions across categories** | Boxplot or Violinplot | `sns.boxplot(data=df, x="cat", y="val", hue="cat", legend=False)` |
| **Relationship between 2 numeric vars** | Scatterplot (+ regression) | `sns.scatterplot(data=df, x="x", y="y", hue="grp")` |
| **2D matrix / Pivot / Correlations** | Heatmap | `sns.heatmap(matrix, annot=True, fmt=".2f", cmap="coolwarm")` |

### Essential Pandas & DuckDB One-Liners
```python
# Inspect
df.info(); df.describe(); df.isna().mean().sort_values(ascending=False)

# Clean & Transform (Method Chaining)
df = (
    df.rename(columns=str.lower)
      .drop_duplicates(subset=["id"])
      .assign(date=lambda d: pd.to_datetime(d["date"], errors="coerce"))
      .query("amount > 0")
)

# GroupBy (Named Aggregations)
df.groupby("region", observed=True).agg(
    rev=("amount", "sum"), avg=("amount", "mean"), n=("id", "nunique")
).reset_index()

# Group-wise % of total (Transform)
df["pct_of_region"] = df["amount"] / df.groupby("region")["amount"].transform("sum")

# Safe Merge (prevents silent row multiplication)
orders.merge(customers, on="customer_id", how="left", validate="many_to_one")

# Instant SQL on a Pandas DataFrame via DuckDB
import duckdb
top_5 = duckdb.sql("SELECT region, SUM(amount) AS rev FROM df GROUP BY 1 ORDER BY 2 DESC LIMIT 5").df()
```

---
*Happy analyzing! Remember: tools change every few years, but clean thinking, skepticism of aggregated numbers, and connecting data to real human decisions will make you unstoppable.*

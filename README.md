# Python & Data Science Learning Portfolio

A structured learning portfolio containing notes, practical Python examples, course outlines, practice checklists, and original IBM/Cognitive Class certificates.

## Courses in this repository

| # | Course | Main topics | Certificate file |
|---|---|---|---|
| 1 | [Version Control with Git](courses/01-version-control-with-git/README.md) | Git repositories, commits, history, branches, merges, tags, undoing changes | Not supplied |
| 2 | [Introduction to Python Programming](courses/02-introduction-to-python/README.md) | Python syntax, types, data structures, control flow, functions, scripting | Not supplied |
| 3 | [Python for Data Science](courses/03-python-for-data-science-ibm/README.md) | Python basics, data structures, files, NumPy, APIs | IBM certificate included |
| 4 | [Data Visualization with Python](courses/04-data-visualization-with-python-ibm/README.md) | Visualization tools, charts, advanced visualization, geospatial data | IBM certificate included |
| 5 | [Machine Learning with Python](courses/05-machine-learning-with-python-ibm/README.md) | Regression, classification, clustering, recommender systems | IBM certificate included |
| 6 | [Data Analysis with Python](courses/06-data-analysis-with-python-ibm/README.md) | Wrangling, EDA, model development, evaluation | IBM certificate included |
| 7 | [NumPy, Pandas, Matplotlib](courses/07-numpy-pandas-matplotlib/README.md) | Anaconda, Jupyter, NumPy, Pandas, Matplotlib, Seaborn | Not supplied |
| 8 | [Pandas — Kaggle Learn](courses/08-kaggle-pandas/README.md) | Reading, selecting, summaries, grouping, missing values, combining | Not supplied |

## Certificates

Four original IBM/Cognitive Class certificate PDFs and their image previews are included. View the [certificate gallery](certificates/README.md).

### Certificate previews

| Python 101 for Data Science | Data Visualization with Python |
|---|---|
| ![Python 101 certificate](certificates/previews/IBM_Python_101_for_Data_Science_PY0101EN.png) | ![Data Visualization certificate](certificates/previews/IBM_Data_Visualization_with_Python_DV0101EN.png) |

| Machine Learning with Python | Data Analysis with Python |
|---|---|
| ![Machine Learning certificate](certificates/previews/IBM_Machine_Learning_with_Python_ML0101EN.png) | ![Data Analysis certificate](certificates/previews/IBM_Data_Analysis_with_Python_DA0101EN.png) |

## Run the examples

### 1. Open in VS Code

Extract/download this repository and open the `python-data-science-learning` folder in VS Code.

### 2. Create a virtual environment

**Windows PowerShell**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Run an example

```bash
python examples/numpy_basics.py
python examples/pandas_basics.py
python examples/matplotlib_basics.py
```

Some course-specific practice files also use scikit-learn. They are in their respective course folders.

## Push this project to GitHub

Create a new empty repository on GitHub, then run these commands from this folder. Replace the URL with your own repository URL.

```bash
git init
git add .
git commit -m "Add Python and data science learning portfolio"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

## Repository structure

```text
python-data-science-learning/
├── certificates/
│   ├── previews/                 # PNG previews displayed by GitHub
│   └── *.pdf                     # Original certificate documents
├── courses/
│   ├── 01-version-control-with-git/
│   ├── 02-introduction-to-python/
│   ├── 03-python-for-data-science-ibm/
│   ├── 04-data-visualization-with-python-ibm/
│   ├── 05-machine-learning-with-python-ibm/
│   ├── 06-data-analysis-with-python-ibm/
│   ├── 07-numpy-pandas-matplotlib/
│   └── 08-kaggle-pandas/
├── examples/
├── requirements.txt
└── README.md
```

## Important note

This repository fills in the course outlines with original study notes, explanations, examples, and practice checklists based on the topics supplied. It does not claim that every external lesson or exercise has been completed, and it does not reproduce proprietary course materials or exam answers. Add your own completed work and datasets as you progress.

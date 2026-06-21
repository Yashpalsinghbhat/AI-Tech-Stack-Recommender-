# Tech Stack Recommender System 🚀

A production-ready technical career recommendation system developed for **DecodeLabs (Project 3: AI Recommendation Logic)**. This system utilizes Content-Based Filtering, leveraging **TF-IDF (Term Frequency-Inverse Document Frequency)** vector mapping and **Cosine Similarity** to match a user's skills to various professional roles.

---

## 📌 Table of Contents
1. [Overview](#-overview)
2. [Input-Process-Output (IPO) Architecture](#-input-process-output-ipo-architecture)
3. [Mathematical Principles](#-mathematical-principles)
   - [1. TF-IDF Vectorization](#1-tf-idf-vectorization)
   - [2. Cosine Similarity](#2-cosine-similarity)
4. [File Structure](#-file-structure)
5. [Installation & Setup](#-installation--setup)
6. [Usage Guide](#-usage-guide)
7. [Cold-Start Fallback Mechanism](#-cold-start-fallback-mechanism)

---

## 🔍 Overview
Finding the right technical career path based on a set of skills can be challenging. This recommender system automates this process by representing technical career paths as documents containing skill keywords, mapping a user's input profile onto the same vector space, and calculating similarity metrics.

The system supports **6 primary technical roles** out of the box:
- **Data Scientist**: Machine learning, statistical analysis, Python, pandas, Deep Learning.
- **DevOps Engineer**: Infrastructure management, CI/CD pipelines, Docker, Kubernetes, AWS.
- **Backend Developer**: Server-side logic, API development, databases, Python, Java, Go.
- **Frontend Developer**: Client-side development, CSS, HTML, JavaScript, React, Vue.
- **Cyber Security Analyst**: Penetration testing, cryptography, network security, firewalls.
- **Cloud Architect**: Cloud systems design, AWS, Azure, GCP, microservices.

---

## 🏗️ Input-Process-Output (IPO) Architecture

The application is structured around a strict 4-step pipeline: **Ingestion ➡️ Scoring ➡️ Sorting ➡️ Filtering**.

```
  ┌─────────────────────────────────────────────────────────────┐
  │                           INPUT                             │
  │  - Minimum of 3 User-provided Technical Skills              │
  │    (e.g., "Python, Machine Learning, SQL")                  │
  └──────────────────────────────┬──────────────────────────────┘
                                 │
                                 ▼
  ┌─────────────────────────────────────────────────────────────┐
  │                          PROCESS                            │
  │                                                             │
  │  1. INGESTION                                               │
  │     - Parse, lowercase, and trim leading/trailing spaces.   │
  │     - Perform validation checks (ensure >= 3 skills).       │
  │                                                             │
  │  2. SCORING (TF-IDF & Cosine Similarity)                    │
  │     - Generate a skills dataset from 'raw_skills.csv'.      │
  │     - Fit TfidfVectorizer on dataset with comma tokenizer.   │
  │     - Transform user and database skills into TF-IDF vectors.│
  │     - Compute Cosine Similarity between user & role vectors.│
  │                                                             │
  │  3. SORTING                                                 │
  │     - Arrange technical roles by descending similarity score.│
  │                                                             │
  │  4. FILTERING                                               │
  │     - Select and format the "Top-3" best career paths.      │
  │     - Trigger cold-start fallback if similarity is all 0.   │
  └──────────────────────────────┬──────────────────────────────┘
                                 │
                                 ▼
  ┌─────────────────────────────────────────────────────────────┐
  │                          OUTPUT                             │
  │  - Beautiful CLI Table displaying Top-3 matches:            │
  │    * Rank (#1, #2, #3)                                      │
  │    * Career Recommendation Role                             │
  │    * Match Percentage Score (%)                             │
  │    * Match Status (Strong, Moderate, Low, or Fallback)      │
  └─────────────────────────────────────────────────────────────┘
```

---

## 🧮 Mathematical Principles

### 1. TF-IDF Vectorization
TF-IDF calculates a numerical score representing how important a skill keyword is to a technical role profile relative to the entire dataset of roles.

*   **Term Frequency ($TF(t, d)$)**: The proportion of occurrence of a skill $t$ in a role profile $d$.
    $$TF(t, d) = \frac{\text{Count of skill } t \text{ in role } d}{\text{Total skills listed for role } d}$$

*   **Inverse Document Frequency ($IDF(t)$)**: Measures how common or rare a skill is across all roles. If a skill appears in every role, its IDF is lower.
    $$IDF(t) = \log\left(\frac{1 + N}{1 + DF(t)}\right) + 1$$
    *Where $N$ is the total number of roles, and $DF(t)$ is the number of roles that contain skill $t$.*

*   **TF-IDF Formula**:
    $$TF\text{-}IDF(t, d) = TF(t, d) \times IDF(t)$$

### 2. Cosine Similarity
To score how closely the user's skill profile matches a technical role, we compute the cosine of the angle between their TF-IDF vector representations ($A$ and $B$).

$$Cosine(A, B) = \frac{A \cdot B}{\|A\| \|B\|} = \frac{\sum_{i=1}^{n} A_i B_i}{\sqrt{\sum_{i=1}^{n} A_i^2} \sqrt{\sum_{i=1}^{n} B_i^2}}$$

*   A score of **$1.0$ (100%)** indicates identical normalized skill distributions.
*   A score of **$0.0$ (0%)** indicates zero overlapping skills.

---

## 📂 File Structure

```text
Tech-Stack-Recommender/
│
├── data_provider.py    # Generates simulated raw_skills.csv, loads dataset
├── recommender.py     # Implements the 4-step recommendation pipeline
├── app.py             # Main CLI executable (colorized tables and validation)
├── requirements.txt   # Python dependency versions
└── README.md          # Project documentation (this file)
```

---

## ⚙️ Installation & Setup

1.  **Clone or Navigate** to your local project directory:
    ```bash
    cd Tech-Stack-Recommender
    ```

2.  **Create a Virtual Environment** (Recommended):
    ```bash
    python -m venv venv
    ```
    Activate the environment:
    *   **Windows**:
        ```powershell
        .\venv\Scripts\activate
        ```
    *   **macOS / Linux**:
        ```bash
        source venv/bin/activate
        ```

3.  **Install Required Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

---

## 🎮 Usage Guide

Run the main application:
```bash
python app.py
```

### Example Usage Run:
1.  On startup, the program will automatically initialize the dataset and generate the local `raw_skills.csv` data sheet.
2.  Input three or more skills at the prompt:
    ```text
    Step 1/4: Enter at least 3 skills you possess (comma-separated):
    👉 Python, Machine Learning, Pandas
    ```
3.  The console will print out the step-by-step progress and output the results:
    ```text
    🎉  TOP CAREER RECOMMENDATIONS FOR YOU:
    
    ┌──────┬──────────────────────────────┬──────────────────┬───────────────────────┐
    │ Rank │ Career Recommendation        │ Match Score      │ Match Status          │
    ├──────┼──────────────────────────────┼──────────────────┼───────────────────────┤
    │ #1   │ Data Scientist               │ 54.2%            │ Moderate Match        │
    │ #2   │ Backend Developer            │ 10.6%            │ Low Match             │
    │ #3   │ DevOps Engineer              │ 0.0%             │ No Direct Match       │
    └──────┴──────────────────────────────┴──────────────────┴───────────────────────┘
    ```

---

## ❄️ Cold-Start Fallback Mechanism
If a user inputs skills that are completely unknown to the system database (e.g., `Woodcarving, Gardening, Painting`), the similarity calculations will yield $0.0$ scores across all profiles.

Instead of crashing or outputting empty matches, the recommender intercepts this state and outputs trending/default roles (**Data Scientist, Backend Developer, and DevOps Engineer**) with a **Cold-Start Fallback** badge.

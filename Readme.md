# Weekend Getaway Ranker

[![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Ever spent more time planning a weekend trip than actually enjoying it? This project is a Python-based recommendation engine that identifies the best travel destinations from any source city in India. 

Instead of just giving you a random list, it uses a **weighted scoring algorithm** to find spots that balance high quality with low travel effort.

---

##  How It Works

The "Getaway Score" is calculated by looking at three main pillars. You can easily tweak these weights in the code if you're someone who doesn't mind a long drive for a 5-star view!

### The Scoring Logic
* **Distance (40%)**: Prioritizes closer locations. A weekend trip shouldn't feel like a cross-country expedition.
* **Rating (40%)**: Pulls user ratings to ensure the destination is actually worth the visit.
* **Significance (20%)**: Uses entrance fees and site type as a proxy for how "must-see" a location is.



---

##  Tech Stack

* **Language**: Python 3.x
* **Libraries**: 
    * `pandas` & `numpy` for the heavy lifting/data cleaning.
    * `kagglehub` for automated data fetching.
* **Dataset**: Uses the *Travel Dataset (India's Must-See Places)* fetched directly from Kaggle.

---

##  Getting Started

### 1. Prerequisites
Make sure you have Python installed. You can check by typing `python --version` in your terminal.

### 2. Installation
Clone the repo and install the dependencies:


cd weekend-getaway-ranker
pip install pandas numpy kagglehub
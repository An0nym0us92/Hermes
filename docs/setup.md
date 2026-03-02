# Hermes Setup Guide

## 1. Clone the repository

git clone <repo_url>
cd hermes

## 2. Create virtual environment

python -m venv venv

## 3. Activate virtual environment

Windows:
venv\Scripts\activate

Linux/macOS:
source venv/bin/activate

## 4. Upgrade pip

python -m pip install --upgrade pip

## 5. Install dependencies

pip install -r requirements.txt

## 6. Run Hermes

python main.py
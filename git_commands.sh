#!/usr/bin/env bash
# Run from inside the project folder. Creates 8 meaningful commits, a dev branch and a merge.
# Before the last step, create an EMPTY repo on github.com and replace <URL>.
set -e
git init -b main
git config user.name  "Saral Kasaundhan"      # <-- change
git config user.email "asmitkasaundhan372@gmail.com" # <-- change

git add .gitignore requirements.txt pytest.ini
git commit -m "Initial commit: gitignore, requirements and pytest config"

git add README.md docs/design_document.md
git commit -m "Add README and software design document"

git checkout -b dev

git add data/generate_dataset.py data/crime_data.csv
git commit -m "Add reproducible simulated crime dataset generator"

git add src/crime_analysis/__init__.py src/crime_analysis/data_loader.py src/crime_analysis/preprocessing.py
git commit -m "Implement data loading and preprocessing modules"

git add src/crime_analysis/analysis.py src/crime_analysis/visualization.py src/crime_analysis/report.py main.py
git commit -m "Add analysis, visualization, report modules and CLI"

git add tests/
git commit -m "Add pytest unit tests for valid, missing and invalid data"

git add notebooks/analysis.ipynb
git commit -m "Add Jupyter notebook demonstrating analysis"

git add docs/test_results.txt
git commit -m "Add test execution results"

git checkout main
git merge dev --no-ff -m "Merge dev branch into main"
git log --oneline --graph

# git remote add origin <URL>
# git push -u origin main dev

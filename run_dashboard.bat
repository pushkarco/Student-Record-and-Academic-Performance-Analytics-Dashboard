@echo off
python -m pip install -r requirements.txt
python -m scripts.prepare_data
python -m streamlit run app.py
pause

python -m pip show pandas >nul 2>&1

if errorlevel 1 (
    python -m pip install pandas
)

python .\projeto_intermedio_b.py
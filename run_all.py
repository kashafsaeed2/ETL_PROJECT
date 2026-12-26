import subprocess
import sys

scripts = [
    "Extract.py",
    "extract_air_quality.py",
    "transform.py",
    "transform_air_quality.py",
    "validate.py",
    "validate_air_quality.py",
    "load.py",
    "ccombined_analysis.py",
    "analysis.py",
    "combined_graphs.py",
    "eda_pm25.py",
]

for script in scripts:
    print(f"\n===== {script} =====", flush=True)
    subprocess.run([sys.executable, script], check=True)

print("\n===== Website =====", flush=True)
subprocess.run([sys.executable, "-m", "streamlit", "run", "app2.py", "--theme.base", "light"])
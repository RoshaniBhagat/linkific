import subprocess
import sys
import os

print("=" * 60)
print("DAY 19 RESEARCH PIPELINE")
print("=" * 60)

# Folder containing this file
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

scripts = [
    "generate_dataset.py",
    "data_collection.py",
    "preprocess.py",
    "descriptive_analysis.py",
    "hypothesis_testing.py",
    "visualization.py"
]

for script in scripts:
    script_path = os.path.join(SCRIPT_DIR, script)

    print(f"\nRunning {script}")

    result = subprocess.run([sys.executable, script_path])

    if result.returncode != 0:
        print(f"\nError while executing {script}")
        break

print("\nPipeline Completed Successfully")
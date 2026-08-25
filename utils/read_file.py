from pathlib import Path
import yaml

PROJECT_ROOT = Path(__file__).resolve().parents[1]
def read_yaml(filename):
    file_path = PROJECT_ROOT / 'data' / filename
    with file_path.open("r",encoding = "UTF-8") as f:
        return yaml.safe_load(f)



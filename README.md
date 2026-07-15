# Python Utilities

Collection of reusable Python utility modules for everyday development tasks.

## Modules

| Module | Description |
|--------|-------------|
| `file_utils.py` | File/directory operations, hashing, recursive walking |
| `data_utils.py` | CSV/JSON reading/writing, dict flattening, list chunking |
| `sys_utils.py` | System info, command execution, PATH lookup |

## Usage

```python
from src.file_utils import ensure_dir, file_hash
from src.data_utils import read_json, flatten_dict
from src.sys_utils import system_info

ensure_dir("output/data")
hash_val = file_hash("input.txt")
info = system_info()
```

## Tests

```bash
pip install pytest
python -m pytest tests/ -v
```

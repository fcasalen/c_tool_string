## c_tool_string
![coverage](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Ffcasalen%2Fc_tool_string%2Frefs%2Fheads%2Fmain%2Fcoverage_state.json&query=%24.totals.percent_covered_display&suffix=%25&label=coverage
)
![versions](https://img.shields.io/badge/python-3.11+-blue)
[![license](https://img.shields.io/badge/license-MIT-green)](./LICENSE)

check for strings in py files in a folder (and subfolder). Its default doesn't consider case sensitivity or accents and punctuation

## Installation
```bash
pip install git+https://github.com/fcasalen/c_tool_string.git
```

## Usage Examples

Command line interface:
```bash
# storing a folder (it will be saved and the next commands will search strings in that folder)
c_tool_string -f folder

# checking for "oi" string in current directory
c_tool_string oi

# checking for "oi" string in current folder but considering case sensitive and not removing accents marks and punctuation when comparing
c_tool_string oi -cs -drpa
```

Python API:
```python
from c_tool_string import c_tool_string

# checking for "oi" in folder "folder"
# c_tool_string function has should_print argument. If true, will print the results
c_tool_string(string="oi", folder_path="folder")

# comparing considering case_sensitive and not removing accents marks and punctuation
c_tool_string(string="oi", folder_path="folder", case_sensitive=True, dont_remove_punctuation_accents_marks=True)
```

## Development
Feel free to contribute! Fork the repository, make your changes, and submit a pull request.

Run the following commands to set up pre-commit hooks for code quality and security checks and to check for any secrets in the codebase before committing.

```bash
pre-commit install
detect-secrets scan > .secrets.baseline
```

from argparse import ArgumentParser
from pathlib import Path
from re import escape, findall

from rich.console import Console
from tqdm import tqdm
from unidecode import unidecode

from . import printer


def c_tool_string(
    string: str,
    folder_path: str | Path,
    encoding: str = "utf-8",
    case_sensitive: bool = False,
    dont_remove_punctuation_accents_marks: bool = False,
):
    """returns a dictionary with keys as file_paths and value the number of
    times the string was found in that file.

    Args:
        string (str): string to search for in files
        encoding (str, optional): encoding to open files. Defaults to "utf-8".
        folder_path (str | Path): path to folder to search in.
        case_sensitive (bool, optional): whether to consider case sensitivity when
            comparing strings.
            Defaults to False.
        dont_remove_punctuation_accents_marks (bool, optional): whether to consider
            punctuation and accents when comparing strings. Defaults to False.

    Raises:
        AssertionError: if string is not a str or folder_path is not a str or Path
            or if folder_path is not a directory

    Returns:
        dict: keys are file paths and values are the number of times the string
            was found in that file
    """
    assert isinstance(string, str), "string must be a str"
    assert isinstance(folder_path, (str, Path)), "folder_path must be a str or Path"
    folder_path = Path(folder_path)
    assert folder_path.is_dir(), "folder_path must be a directory"
    console = Console()
    console.print(f"SEARCHING string {string} in {folder_path}...")
    file_paths = [f for f in folder_path.rglob("*.py") if f.is_file()]
    files = {}
    if not dont_remove_punctuation_accents_marks:
        string = unidecode(string)
    if not case_sensitive:
        string = string.lower()
    total = 0
    for file in tqdm(file_paths, desc="Files assessed", unit="file"):
        with open(file, "r", encoding=encoding) as f:
            data = f.read()
        if not dont_remove_punctuation_accents_marks:
            data = unidecode(data)
        if not case_sensitive:
            data = data.lower()
        count = len(findall(pattern=escape(string), string=data))
        files[str(file)] = 0
        if count:
            files[str(file)] = count
            total += count
    printer.results_table(files=files, string=string, console=console)
    printer.finds_table(files=files, string=string, console=console)
    return files


def cli():
    parser = ArgumentParser(
        description="A script that search strings in py files ina given folder"
    )
    parser.add_argument("string", help="String to search for in files")
    parser.add_argument(
        "-f",
        help="Path to the folder to search in. Default to current directory if not "
        "passed",
    )
    parser.add_argument(
        "-cs", action="store_true", help="compare string considering case sensitivity"
    )
    parser.add_argument(
        "-drpa",
        action="store_true",
        help="don't remove punctuation and accents marks, so it will consider "
        "punctuation and accents marks when comparing strings",
    )
    args = parser.parse_args()
    c_tool_string(
        string=args.string,
        folder_path=Path(args.f) if args.f else Path.cwd(),
        case_sensitive=args.cs,
        dont_remove_punctuation_accents_marks=args.drpa,
    )

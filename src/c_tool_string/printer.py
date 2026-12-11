from rich.console import Console
from rich.table import Table


def results_table(files: dict[str, int], string: str, console: Console):
    """Generates a table with the results of the search for the string
    in the files.

    Args:
        files (dict[str, int]): A dictionary with file paths as keys and
            the number of times the string was found in each file as values.
        string (str): The string that was searched for.
        console (Console): A Rich Console object to print the table.
    """
    table = Table(title=f"Count of '{string}' in each file")
    table.add_column("File", style="cyan", no_wrap=False)
    table.add_column("Count", justify="right")
    table.add_column("Status", style="magenta")
    for file, count in files.items():
        if count:
            table.add_row(file, f"[red bold]{count}[/red bold]", "Found")
        else:
            table.add_row(file, "0", "Not found")
    console.print("\n[bold]Results[/bold]")
    console.print(table)


def finds_table(files: list[tuple[str, int]], string: str, console: Console):
    """Generates a table with the files where the string was found and the
    number of times it was found in each file.

    Args:
        found (list[tuple[str, int]]): A list of tuples with file paths and
            the number of times the string was found in each file.
        string (str): The string that was searched for.
        console (Console): A Rich Console object to print the table.
    """
    found = [[file, count] for file, count in files.items() if count]
    if not found:
        console.print(
            f"\n[red bold]String '{string}' not found in any file![/red bold]"
        )
        return files
    total = sum(count for _, count in found)
    console.print(f"\n[bold]Total finds: {total}[/bold]")
    table = Table(title=f"Finds of '{string}' in each file")
    table.add_column("File", style="cyan", no_wrap=False)
    table.add_column("Count", justify="right")
    for file, count in found:
        table.add_row(file, str(count))
    console.print(table)

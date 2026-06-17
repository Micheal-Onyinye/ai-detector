import typer
import sys
from pathlib import Path
from typing import Optional, List
from rich.console import Console

from ..analysis_coordinator import AnalysisCoordinator
from ..reports.terminal_report import TerminalReport
from ..reports.json_report import JsonReport

app = typer.Typer(help="AI Writing Analyzer - Privacy-first, offline AI detection.")
console = Console()

@app.command()
def analyze(
    files: List[Path] = typer.Argument(None, help="File(s) to analyze. If empty, reads from stdin."),
    advanced: bool = typer.Option(False, "--advanced", "-a", help="Enable advanced mode (requires Ollama)."),
    json_output: bool = typer.Option(False, "--json", "-j", help="Output results in JSON format."),
):
    """
    Analyzes written content to estimate the likelihood of AI assistance.
    """
    mode = "advanced" if advanced else "basic"
    coordinator = AnalysisCoordinator(mode=mode)
    terminal_report = TerminalReport()
    json_report = JsonReport()

    # Handle Stdin
    if not files or (len(files) == 1 and str(files[0]) == "-"):
        if sys.stdin.isatty():
            console.print("[bold red]Error:[/bold red] No files provided and stdin is empty.")
            raise typer.Exit(code=1)
        
        text = sys.stdin.read()
        _process_text(text, coordinator, terminal_report, json_report, mode, json_output)
        return

    # Handle Files
    for file_path in files:
        if not file_path.exists():
            console.print(f"[bold red]Error:[/bold red] File not found: {file_path}")
            continue
            
        try:
            with console.status(f"[bold green]Analyzing {file_path.name}...[/bold green]"):
                data = coordinator.analyze_file(file_path)
            
            if json_output:
                console.print(json_report.generate(data['results']))
            else:
                terminal_report.generate(data['results'], mode, data['contributors'])
                
        except Exception as e:
            console.print(f"[bold red]Error analyzing {file_path}:[/bold red] {str(e)}")

def _process_text(text, coordinator, terminal_report, json_report, mode, json_output):
    try:
        with console.status("[bold green]Analyzing text...[/bold green]"):
            data = coordinator.analyze_text(text)
        
        if json_output:
            console.print(json_report.generate(data['results']))
        else:
            terminal_report.generate(data['results'], mode, data['contributors'])
    except Exception as e:
        console.print(f"[bold red]Error analyzing text:[/bold red] {str(e)}")

if __name__ == "__main__":
    app()

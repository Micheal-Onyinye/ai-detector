from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich import print as rprint
from typing import Dict, Any, List

class TerminalReport:
    """Generates a human-friendly report for the terminal using Rich."""

    def __init__(self):
        self.console = Console()

    def generate(self, results: Dict[str, Any], mode: str, contributors: List[str]):
        self.console.print("\n")
        self.console.print(Panel.fit(
            "[bold blue]AI Writing Analyzer[/bold blue]",
            subtitle="[italic]Privacy-First Writing Analysis[/italic]"
        ))
        
        self.console.print(f"\n[bold]Mode:[/bold] {mode.capitalize()}")
        
        # Main Metrics
        score = results['final_score']
        risk = results['risk_category']
        confidence = results['confidence_label']
        
        self.console.print(f"[bold]AI Likelihood:[/bold] [cyan]{score}%[/cyan]")
        self.console.print(f"[bold]Risk Level:[/bold] {self._colorize_risk(risk)}")
        self.console.print(f"[bold]Confidence:[/bold] {confidence}")
        
        # Signal Breakdown
        table = Table(title="\nSignal Breakdown", box=None)
        table.add_column("Signal", style="magenta")
        table.add_column("Score", justify="right", style="green")
        
        for name, signal_score in results['signals'].items():
            table.add_row(name, f"{round(signal_score, 1)}")
        
        self.console.print(table)
        
        # Top Contributors
        if contributors:
            self.console.print("\n[bold]Top Contributors[/bold]")
            for contributor in contributors:
                self.console.print(f"  {contributor}")
        
        self.console.print("\n" + "="*50 + "\n")

    def _colorize_risk(self, risk: str) -> str:
        if "Strong" in risk:
            return f"[bold red]{risk}[/bold red]"
        elif "Likely AI" in risk:
            return f"[bold yellow]{risk}[/bold yellow]"
        elif "Mixed" in risk:
            return f"[bold blue]{risk}[/bold blue]"
        else:
            return f"[bold green]{risk}[/bold green]"

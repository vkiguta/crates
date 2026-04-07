import typer

app = typer.Typer()

@app.command()
def run():
    typer.echo("Crates is running.")

@app.command()
def dry_run():
    typer.echo("Dry run — no changes made.")

if __name__ == "__main__":
    app()
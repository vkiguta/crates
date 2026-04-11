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

from crates.fetch import get_liked_tracks

@app.command()
def fetch():
    tracks = get_liked_tracks(limit=10)

    for t in tracks:
        print(f"{t['artist']} - {t['name']}")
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

from crates.fetch import get_liked_tracks, enrich_with_audio_features
from crates.categorize import categorize

@app.command()
def categorize_cmd():
    tracks = get_liked_tracks(limit=20)
    tracks = enrich_with_audio_features(tracks)

    for t in tracks:
        category = categorize(t)
        print(f"{t['artist']} - {t['name']} → {category}")
import typer 

app = typer.Typer()

@app.command()
def hello():
    typer.echo("jobpilot will work now ")
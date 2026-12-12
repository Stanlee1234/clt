import typer

app = typer.Typer()

@app.command()
def greet(name: str, excited: bool = False):
    message = f"Hello, {name}"
    if excited:
        message += "!"
    typer.echo(message)

if __name__ == "__main__":
    app()
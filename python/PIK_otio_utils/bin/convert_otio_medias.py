"""A command line tool to convert medias in a OTIO file."""

import sys

from pathlib import Path

import click

from PIK_otio_utils.timeline import convert_all_medias, load_timeline, write_timeline

@click.command(help="A command line tool to convert medias in a OTIO file.")
@click.option(
    "-f", "--format", "format", multiple=False, help="Media format.", type=str
)
@click.argument("input", type=Path, help="Input OTIO file.")
@click.argument("output", type=Path, help="Output for the updated OTIO file.")
def main(input: Path, output: Path, format: str) -> int:
    if not format:
        format = "mp4"

    if not input.exists():
        click.echo(f"Input file does not exist", err=True)
        return 1

    if output.exists():
        click.echo(f"Output file already exists", err=True)
        return 1

    timeline = load_timeline(input)
    write_timeline(convert_all_medias(timeline=timeline, output_format=format), output)

    click.echo(f"File written to: {output.resolve()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

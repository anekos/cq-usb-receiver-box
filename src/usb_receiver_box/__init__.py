from pathlib import Path

import cadquery.vis as vis
import click
from click_cadquery import define_options

from .main import Param, build

TypePath = click.types.Path(path_type=Path)


@click.group()
@click.pass_context
def main(ctx: click.Context) -> None:
    # ctx.obj = App()
    pass


@main.command(name="build")
@define_options(Param)
def command_build(output: Path | None, param: Param, show: bool) -> None:
    result = build(param)

    dist = Path("dist")
    dist.mkdir(exist_ok=True)

    filepath = output if output else dist / param.filename

    result.export(str(filepath))
    print(f"Saved to {filepath}")

    if show:
        vis.show(result)

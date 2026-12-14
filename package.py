name = "PIK_otio_utils"

version = "0.0.1"

authors = ["jandriambolisoa",]

description = """
    A set of python scripts to manage and edit OTIO files.
    """

tools = [
    "convert_otio_medias",
]

build_requires = [
    "python-3+"
]

requires = [
    "python",
    "click",
    "ffmpeg",
    "ffmpeg_python",
    "OpenTimelineIO",
]

uuid = "piktura.otio_utils"

build_command = "python {root}/build.py {install}"

def commands():
    from pathlib import Path

    env.PYTHONPATH.append(Path(f"{root}/python").resolve().as_posix())

    alias(
        "convert_otio_medias", "python {root}/python/PIK_otio_utils/bin/convert_otio_medias.py"
    )
from pathlib import Path
import ffmpeg


def convert_video(input: Path, output: Path, output_format: str = "mp4"):
    """
    Convert a video to another format using ffmpeg-python.

    Args:
        input: Input video file.
        output: Output file path.
        output_format: Target container format (e.g. mp4, mov, avi, mkv).

    Returns:
        Path to the converted file.

    Raises:
        FileNotFoundError: If the input file does not exist.
        ffmpeg.Error: If FFmpeg fails during conversion.
    """
    if not input.exists():
        raise FileNotFoundError(f"Input file does not exist: {input}")

    # Ensure the output file has the requested extension
    output = output.with_suffix(f".{output_format}")

    (
        ffmpeg
        .input(str(input))
        .output(str(output))
        .overwrite_output()
        .run(capture_stdout=True, capture_stderr=True)
    )

    return output
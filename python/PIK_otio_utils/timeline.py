from pathlib import Path
from urllib.parse import urlparse, unquote

import opentimelineio as otio

from PIK_otio_utils.convert import convert_video

def load_timeline(otio_file: Path) -> otio.schema.Timeline:
    return otio.adapters.read_from_file(str(otio_file))

def write_timeline(
    timeline: otio.schema.Timeline,
    output_file: Path,
) -> None:
    otio.adapters.write_to_file(timeline, str(output_file))


def get_medias(timeline: otio.schema.Timeline) -> list[Path]:
    """
    Returns all unique media file paths referenced by a timeline.

    Args:
        timeline: OTIO Timeline object.

    Returns:
        A list of unique media paths in order of appearance.
    """
    medias = []
    seen = set()

    for clip in timeline.find_clips():
        media_ref = clip.media_reference

        if not isinstance(media_ref, otio.schema.ExternalReference):
            continue

        target_url = media_ref.target_url
        if not target_url:
            continue

        parsed = urlparse(target_url)

        if parsed.scheme == "file":
            media_path = Path(unquote(parsed.path))
        else:
            media_path = Path(target_url)

        if media_path not in seen:
            seen.add(media_path)
            medias.append(media_path)

    return medias


def replace_one_media(
    timeline: otio.schema.Timeline,
    original_media: Path,
    new_media: Path,
) -> bool:
    """
    Replace all occurrences of a media reference in an OTIO timeline.

    Returns the updated OTIO Timeline object.
    """

    original_media = str(original_media.resolve())
    new_media = str(new_media.resolve())

    for clip in timeline.find_clips():
        media_ref = clip.media_reference

        if (
            isinstance(media_ref, otio.schema.ExternalReference)
            and media_ref.target_url == original_media
        ):
            media_ref.target_url = new_media

    return timeline


def convert_all_medias(
    timeline: otio.schema.Timeline,
    output_format: str = "mp4",
) -> otio.schema.Timeline:
    """
    Convert all media files referenced by the timeline and update the
    timeline to point to the converted files.

    Returns:
        The updated timeline.
    """

    for media in get_medias(timeline):

        if media.suffix.lower() == f".{output_format.lower()}":
            continue

        output_media = media.with_suffix(f".{output_format}")

        convert_video(
            input=media,
            output=output_media,
            output_format=output_format,
        )

        replace_one_media(
            timeline=timeline,
            original_media=media,
            new_media=output_media,
        )

    return timeline
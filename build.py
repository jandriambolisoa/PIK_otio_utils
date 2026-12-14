import os
import os.path
import shutil
import sys

from pathlib import Path

# from rez.resolved_context import ResolvedContext


def build(source_path, build_path, install_path, targets):

    def _build():
        src_py = os.path.join(source_path, "python")
        dest_py = os.path.join(build_path, "python")

        if not os.path.exists(dest_py):
            shutil.copytree(src_py, dest_py)

        src_tests_py = os.path.join(source_path, "tests")
        dest_tests_py = os.path.join(build_path, "tests")

        if not os.path.exists(dest_tests_py):
            shutil.copytree(src_tests_py, dest_tests_py)

        # # Build the documentation.
        # doc_src_path = Path(source_path) / "python" / "PIK_usd_utils"
        # doc_path = Path(build_path) / "docs"
        # doc_path.mkdir(parents=True, exist_ok=True)
        #
        # doc_builder_context = ResolvedContext(
        #     ["pdoc", "usd-core"]
        # )
        # doc_builder_context.execute_shell(
        #     command=f"python -m pdoc -o {str(doc_path.resolve())} --docformat google --mermaid {str(doc_src_path.resolve())}",
        #     block=True,
        # )

    def _install():

        for folder in ("python", "tests"):
            src = os.path.join(build_path, folder)
            dest = os.path.join(install_path, folder)

            if os.path.exists(dest):
                shutil.rmtree(dest)

            shutil.copytree(src, dest)

        # # Install the documentation.
        # src = Path(build_path) / "docs"
        # dest = Path(install_path) / "docs"
        #
        # if dest.exists():
        #     shutil.rmtree(str(dest.resolve()))
        #
        # shutil.copytree(str(src.resolve()), str(dest.resolve()))

    _build()

    if "install" in (targets or []):
        _install()


if __name__ == "__main__":
    build(
        source_path=os.environ["REZ_BUILD_SOURCE_PATH"],
        build_path=os.environ["REZ_BUILD_PATH"],
        install_path=os.environ["REZ_BUILD_INSTALL_PATH"],
        targets=sys.argv[1:],
    )

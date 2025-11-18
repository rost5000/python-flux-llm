import os
import sys
from setuptools import setup, find_packages
import subprocess
from setuptools.command.build_py import build_py


class OpenApiGenerate(build_py):
    """Custom build command to run a pre-build script."""

    def run(self):
        print("Generate OpenAPI spec...")
        try:
            subprocess.check_call([sys.executable, os.path.join('llm_summarator','openapi', '__generate.py')], )
        except (subprocess.CalledProcessError, FileNotFoundError) as e:
            print(f"Error running pre-build script: {e}", file=sys.stderr)
            sys.exit(1)

        # Continue with the standard build process
        build_py.run(self)


setup(
    cmdclass={
        'build_py': OpenApiGenerate,
    }
)


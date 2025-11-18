from openapi_generator_cli import run
import os

from shutil import rmtree


def generate_view_models():
    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
    openapi_dir = os.path.join(project_root, 'llm_summarator', 'openapi')
    # Path to the directory where generated models will be placed
    model_dir = os.path.join(project_root, 'llm_summarator', 'infrastructure', 'presentation', 'controller', 'model')

    rmtree(model_dir, ignore_errors=True)

    run([
        "generate",
        "-i", os.path.join(openapi_dir, "openapi.yaml"),
        "-g", "python-flask",
        "-o", project_root,
        "--ignore-file-override", os.path.join(openapi_dir, ".openapi-generator-ignore"),
        "--package-name", "llm_summarator",
        "--model-package", "infrastructure.presentation.controller.model"
    ])

if __name__ == "__main__":
    generate_view_models()
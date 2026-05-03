from __future__ import annotations

from pathlib import Path

from plantuml import PlantUML


DIAGRAM_DIR = Path(__file__).resolve().parents[1] / "diagrams"


def render_all() -> None:
    server = PlantUML(url="https://www.plantuml.com/plantuml/png/")
    for source_file in sorted(DIAGRAM_DIR.glob("*.puml")):
        server.processes_file(str(source_file))
        print(f"Rendered {source_file.name} -> {source_file.with_suffix('.png').name}")


if __name__ == "__main__":
    render_all()

import re
from typing import Dict


def sanitize(text: str) -> str:
    return re.sub(r'[^a-zA-Z0-9_]', '_', text)


def generate_mermaid(design: Dict) -> str:
    layers = design.get("architecture_layers", [])

    if not layers:
        return "graph TD\nEmpty[No Architecture Generated]"

    lines = ["graph LR"]

    previous_layer_nodes = []

    for layer in layers:
        layer_name = sanitize(layer["layer_name"])
        components = layer["components"]

        lines.append(f"subgraph {layer_name}")
        current_nodes = []

        for comp in components:
            node_id = sanitize(comp)
            current_nodes.append(node_id)
            lines.append(f'{node_id}["{comp}"]')

        lines.append("end")

        if previous_layer_nodes:
            for prev in previous_layer_nodes:
                for curr in current_nodes:
                    lines.append(f"{prev} --> {curr}")

        previous_layer_nodes = current_nodes

    return "\n".join(lines)
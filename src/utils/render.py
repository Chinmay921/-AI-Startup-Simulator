"""Utilities for rendering templates and formatting output."""
import os
from pathlib import Path
from jinja2 import Environment, FileSystemLoader
from typing import Dict, Any


def get_template_dir() -> Path:
    """Get the templates directory path."""
    current_file = Path(__file__)
    return current_file.parent.parent / "templates"


def render_template(template_name: str, context: Dict[str, Any]) -> str:
    """
    Render a Jinja2 template with the given context.
    
    Args:
        template_name: Name of the template file (e.g., "pitch_deck.md.j2")
        context: Dictionary of variables to pass to the template
        
    Returns:
        Rendered template as string
    """
    template_dir = get_template_dir()
    env = Environment(loader=FileSystemLoader(str(template_dir)))
    template = env.get_template(template_name)
    return template.render(**context)


def save_output(filename: str, content: str) -> Path:
    """
    Save content to the outputs directory.
    
    Args:
        filename: Name of the output file
        content: Content to save
        
    Returns:
        Path to the saved file
    """
    output_dir = Path(__file__).parent.parent.parent / "outputs"
    output_dir.mkdir(exist_ok=True)
    
    output_path = output_dir / filename
    output_path.write_text(content, encoding="utf-8")
    
    return output_path


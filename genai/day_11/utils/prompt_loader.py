from pathlib import Path

class DefaultDict(dict):
    def __missing__(self, key):
        return "{" + key + "}"

def load_prompt(template_name, **kwargs):
    path = Path("prompt_templates") / template_name
    template = path.read_text()
    return template.format_map(DefaultDict(kwargs))

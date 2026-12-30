from dataclasses import dataclass
from typing_extensions import Any, Callable

@dataclass
class Menu:
    id: str
    label: str
    fungsi: Callable[..., Any]

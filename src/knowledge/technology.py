from dataclasses import dataclass


@dataclass(frozen=True)
class Technology:

    name: str

    aliases: list[str]
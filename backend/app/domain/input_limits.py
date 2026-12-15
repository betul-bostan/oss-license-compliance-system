from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class InputLimits:
    max_bytes: int = 8 * 1024 * 1024
    max_depth: int = 64

    def __post_init__(self) -> None:
        if not 1 <= self.max_bytes <= 64 * 1024 * 1024:
            raise ValueError("File size limit must be between 1 byte and 64 MiB")
        if not 1 <= self.max_depth <= 128:
            raise ValueError("JSON depth limit must be between 1 and 128")

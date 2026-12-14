"""Find the models of the hub and the paths of their files."""
import json
import shutil
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

_PACKAGE = Path(__file__).resolve().parent
# The installed package has the model files in data/. In the repository they are in docs/.
_DATA = _PACKAGE / "data"
if not _DATA.is_dir():
    _DATA = _PACKAGE.parent / "docs" / "static" / "models"


@lru_cache(maxsize=1)
def _database() -> dict:
    return json.loads((_PACKAGE / "database.json").read_text(encoding="utf-8"))["resources"]


@dataclass(frozen=True)
class MsxModel:
    """One model of the hub.

    Attributes
    ----------
    id : `str`
        ID of the model, e.g. "arsenic-net3".
    info : `dict`
        Entry of the model in the database: name, species, license, files, etc.
    """
    id: str
    info: dict

    def _paths(self, role: str) -> list[Path]:
        return [_DATA / self.id / f["name"] for f in self.info["files"] if f["role"] == role]

    @property
    def msx(self) -> Path:
        """Path of the main MSX file."""
        return self._paths("msx")[0]

    @property
    def msx_variants(self) -> list[Path]:
        """Paths of the other MSX files of the model."""
        return self._paths("msx")[1:]

    @property
    def inp(self) -> Path | None:
        """Path of the network file, or None if the model has no network."""
        return next(iter(self._paths("inp")), None)

    def copy(self, folder: str) -> list[Path]:
        """Copy the files of the model to a folder, for example to change them.

        Raises `FileExistsError` if one of the files is already there.
        """
        target = Path(folder)
        files = self._paths("msx") + self._paths("inp")
        for f in files:
            if (target / f.name).exists():
                raise FileExistsError(target / f.name)
        target.mkdir(parents=True, exist_ok=True)
        return [Path(shutil.copy(f, target)) for f in files]


def list_models() -> list[str]:
    """Return the IDs of all models."""
    return sorted(_database())


def load(model_id: str) -> MsxModel:
    """Return the model with the given ID."""
    if model_id not in _database():
        raise ValueError(f"Unknown model '{model_id}'. Available models: {', '.join(list_models())}")
    return MsxModel(model_id, _database()[model_id])

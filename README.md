# WaterMSXHub
[![pypi](https://img.shields.io/pypi/v/water-msx-hub.svg)](https://pypi.org/project/water-msx-hub/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
![PyPI - Python Version](https://img.shields.io/pypi/pyversions/water-msx-hub)
[![tests](https://github.com/KIOS-Research/WaterMSXHub/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/KIOS-Research/WaterMSXHub/actions/workflows/tests.yml)
[![Website](https://img.shields.io/website?url=https%3A%2F%2Fkios-research.github.io%2FWaterMSXHub%2F&label=docs)](https://kios-research.github.io/WaterMSXHub/)
[![Downloads](https://img.shields.io/pepy/dt/water-msx-hub)](https://pepy.tech/project/water-msx-hub)
[![Downloads per month](https://img.shields.io/pypi/dm/water-msx-hub)](https://pepy.tech/project/water-msx-hub)

A collection of EPANET-MSX models for water quality in water distribution networks. Each model has its
`.msx` file, the `.inp` file of its network if one is available, the source and license of every file, and the
result of a test run. A test run shows that the files work together. It does not validate the chemistry.

WaterMSXHub follows the idea and the layout of the
[WaterBenchmarkHub](https://github.com/WaterFutures/WaterBenchmarkHub), a platform for benchmarks and data sets
of water distribution networks. Use the WaterBenchmarkHub for networks and benchmarks, and WaterMSXHub for
multi-species water quality models.

The website is available at
[https://kios-research.github.io/WaterMSXHub](https://kios-research.github.io/WaterMSXHub/), with one page per model.
The models are also available as the Python package *water-msx-hub*.

## Installation

The package supports Python 3.10 - 3.15. It contains the model files and needs no other packages.

### PyPI

```
pip install water-msx-hub
```

### Git

```
git clone https://github.com/KIOS-Research/WaterMSXHub.git
cd WaterMSXHub
pip install .
```

## Quick example

```python
from water_msx_hub import list_models, load

print(list_models())

model = load("arsenic-net3")
print(model.info["species"])
print(model.msx, model.inp)
```

To run a model with [EPyT](https://github.com/OpenWaterAnalytics/EPyT) (`pip install "epyt>=2.3.5.5"`), work on a copy of
its files, because EPyT writes temporary files next to them:

```python
from epyt import epanet
from water_msx_hub import load

msx, *variants, inp = load("arsenic-net3").copy("my_folder")
d = epanet(str(inp))
d.loadMSXFile(str(msx))
result = d.getMSXComputedQualityNode()
print(d.getMSXSpeciesNameID())
print(result.Time, result.Quality)
d.unloadMSX()
d.unload()
```

## How to contribute

Open an issue to suggest a model or report a problem.

A model that is not published elsewhere can be added here directly. Put its `.msx` and `.inp` files in a new folder
`docs/static/models/<model-id>/`, with a `model.toml` like those of the other models, and open a pull request.

Run the tests with `python -m unittest discover tests`.

## License

MIT license, see [LICENSE](https://github.com/KIOS-Research/WaterMSXHub/blob/main/LICENSE). It covers the code and
the website of the hub. The model files keep the licenses of their sources (MIT, BSD-3-Clause, EUPL-1.2 or GPL-3.0), which
are named in the `model.toml` of each model.

The layout of the website is based on the WaterBenchmarkHub (MIT). The website also uses Bootstrap (MIT) and
Bootstrap Icons (MIT). All license texts are in
[docs/static/licenses/](https://github.com/KIOS-Research/WaterMSXHub/tree/main/docs/static/licenses).

This project is not affiliated with or endorsed by the EPA or the authors of the models.

## How to cite

If you use WaterMSXHub in your research, please cite it as follows:

```bibtex
@software{Kyriakou_Eliades_WaterMSXHub,
    title = {{WaterMSXHub: A Platform for EPANET-MSX Models}},
    author = {Kyriakou, Marios S. and Eliades, Demetrios G.},
    year = {2026},
    license = {MIT},
    url = {https://github.com/KIOS-Research/WaterMSXHub}
}
```

Please also cite the source of each model you use. The references are on the page of the model.

## References

- WaterBenchmarkHub: Artelt, A., Giese, K., Vrachimis, S. G., Eliades, D. G., Polycarpou, M. M., and Hammer, B.
  (2025). The WaterBenchmarkHub: A Platform for Benchmarks in Water Distribution Networks. The University of
  Sheffield. https://doi.org/10.15131/SHEF.DATA.29921051.V1
- EPANET-MSX: Shang, F., Rossman, L. A., and Uber, J. G. (2023).
  [EPANET-MSX 2.0 User Manual](https://github.com/USEPA/EPANETMSX/blob/master/Doc/EPANETMSX.pdf).
  EPA/600/R-22/199. U.S. Environmental Protection Agency, Cincinnati, OH.
- EPANET-MSX: Shang, F., Uber, J. G., and Rossman, L. A. (2008). Modeling Reaction and Transport of Multiple
  Species in Water Distribution Systems. Environmental Science & Technology, 42(3), 808-814.
  https://doi.org/10.1021/es072011z

The references of each model are on its page.

# Time-series forecasting

Comparison of Chronos, seasonal naive, and linear regression forecasts on the PhysioNet/CinC Challenge 2010 signals.

## Data

Download the [Challenge 2010 dataset](https://physionet.org/content/challenge-2010/1.0.0/) from PhysioNet. The complete archive is available as [2010-data.tar.gz](https://archive.physionet.org/physiobank/database/challenge/2010/2010-data.tar.gz).

Extract the archive and place the three dataset folders directly inside `data/raw`:

```text
data/raw/
├── set-a/
├── set-b/
└── set-c/
```

Keep the original `.hea`, `.dat`, `.missing`, and `RECORDS` files in each set folder. Avoid adding an extra directory level between `data/raw` and the set folders.

## Run the analysis

With `make` and `uv` installed and the data in `data/raw`, run this command from the project root:

```bash
make all
```

The [Makefile](Makefile) uses `uv` to provide the project dependencies, `nbconvert`, and Darts. It executes preprocessing, initial analysis, baselines, Chronos, and model comparison sequentially, stopping if a notebook fails. Notebook outputs are saved in place, and the `paper/` folder is created for figures. The data download is not part of this command.

## Notebook run order

To run the workflow manually, first execute [dataset_preprocessing.ipynb](notebooks/dataset_preprocessing.ipynb) to generate the files under `data/processed`. Then run the cells in each notebook from top to bottom, following this order:

1. [InitialAnalysis_AllChannels.ipynb](notebooks/InitialAnalysis_AllChannels.ipynb): analyze stationarity and seasonality, and save the estimated periods used by the baselines.
2. [Baselines_AllChannels.ipynb](notebooks/Baselines_AllChannels.ipynb): generate seasonal naive and linear regression forecasts.
3. [chronos.ipynb](notebooks/chronos.ipynb): generate Chronos forecasts.
4. [model_comparison.ipynb](notebooks/model_comparison.ipynb): load the saved forecasts, convert them to physical units, and compare MAE, RMSE, MAPE, MASE, and Pearson correlation, including performance over the forecast horizon.

Forecast archives are saved under `data/results/baselines/` and `data/results/chronos/`.

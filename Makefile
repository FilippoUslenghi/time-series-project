UV ?= uv

# Add notebook execution and Darts dependencies to the project environment.
RUN_NOTEBOOK = $(UV) run --with nbconvert --with "darts>=0.41" \
	python -m nbconvert --to notebook --execute --inplace \
	--ExecutePreprocessor.timeout=-1

# Use a noninteractive backend when executing from the terminal.
export MPLBACKEND := Agg

.PHONY: all

# Assumes set-a, set-b, and set-c are already downloaded into data/raw/.
# Execute sequentially and update each notebook's saved outputs.
all:
	mkdir -p paper
	$(RUN_NOTEBOOK) notebooks/dataset_preprocessing.ipynb
	$(RUN_NOTEBOOK) notebooks/InitialAnalysis_AllChannels.ipynb
	$(RUN_NOTEBOOK) notebooks/Baselines_AllChannels.ipynb
	$(RUN_NOTEBOOK) notebooks/chronos.ipynb
	$(RUN_NOTEBOOK) notebooks/model_comparison.ipynb

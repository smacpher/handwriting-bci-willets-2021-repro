# Reproducing Willett et al. (2021), Figures 1b–c

This repo reproduces the neural-trajectory heatmaps from Willett et al. (2021), [*High-performance brain-to-text communication via handwriting*](https://doi.org/10.1038/s41586-021-03506-2). It was my final project for Cog Sci 173.

- `reproduction.ipynb`: the full walkthrough (blockwise z-scoring, smoothing, time alignment, PCA, heatmaps), with an appendix on affinewarp.
- `handwritingBCI/`: Willett's code, included as a git submodule. Its `Step1_timeWarp.ipynb` time-aligns the trials.
- `twpca/`: my fork of [twPCA](https://github.com/ganguli-lab/twpca), ported to TensorFlow 2 (submodule).
- `report-figures/`: the figures in my writeup, from my original runs.
- `worklog.md`: notes I kept along the way.

## Running it

1. Clone the repo with the submodule:
   ```
   git clone --recursive https://github.com/smacpher/handwriting-bci-willets-2021-repro.git
   ```
2. Download `handwritingBCIData.tar.gz` from [Dryad](https://doi.org/10.5061/dryad.wh70rxwmv) and extract it to `~/handwritingBCIData`.
3. Time-align the trials by running `handwritingBCI/Step1_timeWarp.ipynb`. It writes `~/handwritingBCIData/RNNTrainingSteps/Step1_TimeWarping/t5.2019.05.08_warpedCubes.mat`. Only that first session is used here, so you can set `dataDirs = ['t5.2019.05.08']` to skip the others. Willett's code targets TensorFlow 1.15. To run it on TensorFlow 2 (e.g. on Apple Silicon):
   - `pip install ./twpca` (installs TensorFlow too)
   - In the notebook, add `tf.compat.v1.disable_v2_behavior()` after `import tensorflow as tf`, and change `tf.reset_default_graph()` to `tf.compat.v1.reset_default_graph()`.
4. Install `numpy scipy scikit-learn matplotlib jupyter` and run `reproduction.ipynb`.

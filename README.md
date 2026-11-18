# farauti_complex_evolution

Analysis code for *A distinct regime of malaria vector evolution in the Pacific*
(Dennis et al.), a population-genomic study of 480 genomes from six taxa of the
*Anopheles farauti* complex.

This repository contains code only. Variant data will be available through Zenodo upon publication, and raw reads from ENA; see the
Data Availability statement of the paper.

## Layout

All analysis code is in Jupyter notebooks, one directory per analysis under
`work/`. Notebooks are stored without outputs. There are two kinds:

- **Analysis and figure notebooks** run top to bottom in a Jupyter kernel and
  produce the results and figures. R notebooks are marked (R).
- **Pipeline notebooks** (`*_pipeline.ipynb`, `msmc_figure_scripts.ipynb`,
  `sk_data_download.ipynb`) hold the code that has to run under SLURM or from
  the command line: batch scripts, array workers and shell pipelines. Each
  script sits in a `%%writefile` cell with a short explanation; running the
  cell writes the script file next to the notebook under its original name,
  and a commented-out cell below it shows how to submit or run it. The written
  files are ignored by git, so the notebook is the single source of the code.

| Directory | Analysis | Paper items | Notebooks (in run order) |
|---|---|---|---|
| `work/njt_pca` | Sample QC, PCA, neighbour-joining trees | Fig 1D-E, S1 | `njt_pca_pipeline`, `genome_njt`, `pca_njt_maps`, `plot_trees` (R), `plot_pca_panels`, `plot_species_pca_stacked`, `plot_map` (R) |
| `work/maps` | Sampling, range and palaeo-coastline maps | Fig 1A-B, 2I | `01_build_paleocoastline_panels` (R), `02_build_ecological_timeline` (R), `03_build_coastal_buffer_overlay`, `04_build_outline_and_topo_svgs`, `05_build_species_range_svgs`, `06_build_species_biology_legend`, `07_build_paleo_farauti_ss_ranges`, `plot_drowning_date_map`, `plot_topo_species_maps`, `topo_map`, `maps_pipeline` |
| `work/diversity_stats` | Nucleotide diversity, heterozygosity, ROH, African comparators | Fig 1C, 2A-C, S2 | `diversity_stats_pipeline`, `sample_coverage`, `cohort_coverage`, `diversity_stats`, `individual_het`, `whole_contig_pi_het`, `malariagen_het_pi`, `roh_inference` |
| `work/local_pca` | Windowed PCA for inversion detection | Fig S3 | `local_pca_pipeline`, `local_pca` |
| `work/admixture` | ADMIXTURE and pong | Fig S4-S5 | `admixture_pipeline`, `admixture_cv`, `plot_pong_consensus` |
| `work/fst` | Hudson's Fst | Fig S6 | `fst_pairwise`, `fst_genome_scan` |
| `work/feems` | fEEMS effective migration surfaces | Fig S7-S8 | `generate_swpacific_grid` (R), `build_swpacific_feems_inputs`, `prepare_feems_inputs`, `plot_grids`, `feems_pipeline`, `feems_farauti_ss`, `feems_hinesorum_oreios` |
| `work/treemix` | TreeMix bootstrap pipeline (modified BITE script) | Fig 1F, S9-S10 | `treemix_pipeline` |
| `work/fbranch` | Dsuite Dtrios / f-branch, TreeMix tree plotting | Fig 1F, S11 | `fbranch_pipeline` |
| `work/msmc` | MSMC2 and MSMC-IM demography and split times | Fig 2D-H, S12-S16 | `scripts/define_groups`, `scripts/select_primary`, `scripts/anchor_taxon_primary`, `scripts/msmc_pipeline`, `msmc_plots`, `msmcim_plots`, `msmc-summaryfigures`, `msmc_figure_scripts`, `plot_single_taxa_M`, `plot_demography_composite` |
| `work/genetic_load` | Variant effect annotation, load, Rxy, ROH purging | Fig 3A-D, S17-S18 | `genetic_load_pipeline`, `genetic_load`, `rxy_plots`, `plot_combined_figure` |
| `work/selection_scans` | H12 / G123 scans, Relate ARG inference and selection | Fig 3E, S19-S20 | `h12`, `g123`, `relate/relate_pipeline`, `selection_scans_pipeline` |
| `work/relate` | Relate Ne(t) plots | Methods | `plot_relate_demos` |
| `work/sk_data` | Contemporary Madang (FNC) samples, G123 scan | Fig S20 | `data_download/sk_data_download`, `metadata/build_sample_metadata`, `analysis/gwss` |
| `work/olfaction_genes` | Chemosensory gene curation | Fig 3F-G, Table S3 | `lookup_agap_by_name`, `olfaction_genes_pipeline` (BLAST steps), `build_corrected_agap_table`, `add_genomic_coords`, `patch_coords_and_notes` |
| `work/selection_over_time` | RelateSelection and CLUES2 at chemosensory sites | Fig 3F-G, Table S4 | `selection_over_time_pipeline`, `olfaction_selection_scan_taxon`, `daf_olfaction_missense_compare`, `validate_relate_vs_msmcim`, `plot_age_sele_clues2` |
| `metadata` | Cohort lookup table | Table S2 | `add_collection_years` |

Two composite figure notebooks import their panels from script files, so run
the relevant `%%writefile` cells first; each notebook says which ones at the
top: `work/msmc/plot_demography_composite`, `work/genetic_load/plot_combined_figure`.

Comments and docstrings inside the code still refer to scripts by their
original names (`plot_pca_panels.py`, for example); a script that became a
notebook kept its name with the `.ipynb` extension.

`work/cohort_labels.py`, `work/cohort_labels.json` and `work/cohort_colours.json`
define the cohort codes and colours used across figures;
`metadata/taxon_cohort_lookup.txt` is the source table for the codes.

## Environment

Python and R dependencies are pinned with [pixi](https://pixi.sh)
(`pixi.toml`, `pixi.lock`): run `pixi install`, then `pixi run jupyter lab` (or
`pixi run <command>`). `dependencies.txt` lists the packages and external tools
the analysis uses, with versions.

External tools called by the pipeline notebooks: MSMC2 v2.1.4, msmc-tools, MSMC-IM,
Relate v1.2.4, CLUES2, Dsuite, TreeMix 1.13, ADMIXTURE, pong, PLINK 1.9,
Beagle 5.5, fEEMS and WinPCA.

## Paths

Scripts locate the project through the `AFC_ROOT` environment variable, which
must point at the top of this repository, with input data under
`$AFC_ROOT/data`:

    export AFC_ROOT=/path/to/farauti_complex_evolution

Set it before starting Jupyter so that notebook kernels inherit it. `sbatch`
passes the variable through to jobs by default. The `#SBATCH --output`
and `--error` lines cannot expand variables and still hold absolute log paths,
as do references to the upstream variant-calling and reference-genome
directories; edit these for your own system.

## Authorship

This readme was written by Claude, and checked by Tristan.
"""Display-only short labels for analysis_cohort values.

Source of truth: metadata/taxon_cohort_lookup.txt (new_name column).
This does NOT touch the analysis_cohort column itself - every existing
analysis/join/groupby keyed on the full cohort string is untouched. Use
this only when rendering a plot legend, axis label, or figure text.

Usage in a notebook:
    import sys
    sys.path.insert(0, '$AFC_ROOT/work')
    from cohort_labels import cohort_label

    ax.legend(labels=[cohort_label(c) for c in cohorts])
"""

import json
import os

_LOOKUP_PATH = os.path.join(os.path.dirname(__file__), "cohort_labels.json")

with open(_LOOKUP_PATH) as _f:
    COHORT_LABELS = json.load(_f)


def cohort_label(analysis_cohort):
    """Short display code for an analysis_cohort value; falls back to the input unchanged if unmapped."""
    return COHORT_LABELS.get(analysis_cohort, analysis_cohort)

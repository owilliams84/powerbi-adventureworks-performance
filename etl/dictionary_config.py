"""The Metric definitions page: which measure it opens on, and the descriptions for
measures that had none. Everything else is etl/milestone_dictionary.py."""

import milestone_dictionary as md
from definitions_config import DESCRIPTIONS

DICTIONARY = md.Config(ref="05 / DEFINITIONS", default_item="Sales PY", descriptions=DESCRIPTIONS)

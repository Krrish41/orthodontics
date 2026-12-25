# -*- coding: utf-8 -*-
"""Builds the Orthodontics portal: python build_master_suite.py

This file holds only what is particular to the subject. Everything else is made by portal-core,
which is edited in the bds-vault repository.
"""

import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [BASE, os.path.join(BASE, "portal-core")]

from content.diagrams_data import FLASHCARDS, LAYMAN_ANALOGIES, generate_svg_schematic
from content.interactive_data import CLASSIFICATION_PRESETS, EXAM_RUBRIC_CRITERIA, SPOTTER_HOTSPOTS
from portal_build import Portal, load_topics

# The content files, in the order the topics appear
TOPIC_FILES = """
    chapters intro_introduction_to_orthodontics growth_general_principles growth_cranial_and_facial growth_dentition_and_occlusion
    growth_functional_development occ_occlusion_basic_concepts occ_classification_of_malocclusion occ_etiology_of_malocclusion occ_habits
    occ_epidemiology_of_malocclusion dx_orthodontic_diagnosis dx_cephalometrics dx_skeletal_maturity_indicators dx_model_analysis
    biomech_biology_of_tooth_movement biomech_mechanics_of_tooth_movement biomech_anchorage biomech_age_factor prev_preventive_orthodontics
    prev_interceptive_orthodontics space_methods_of_gaining_space space_arch_expansion space_extractions appl_general_concepts
    appl_removable_appliances appl_fixed_appliances appl_myofunctional_appliances appl_orthopaedic_appliances corr_treatment_planning
    corr_common_malocclusions corr_class_ii_malocclusion corr_class_iii_malocclusion corr_open_bite corr_crossbite corr_deep_bite
    corr_cleft_lip_palate surg_surgical_orthodontics surg_retention_and_relapse misc_lab_procedures misc_genetics misc_computers
    misc_adult_orthodontics cheat_sheet
""".split()

# Read aloud in full by the Voice Walk
SPEECH = {
   
}

if __name__ == "__main__":
    Portal("ortho", BASE).build(
        load_topics(TOPIC_FILES), "Orthodontics", EXAM_RUBRIC_CRITERIA,
        analogies=LAYMAN_ANALOGIES, flashcards=FLASHCARDS, presets=CLASSIFICATION_PRESETS, diagram=generate_svg_schematic,
        spotters=SPOTTER_HOTSPOTS, speech=SPEECH.items(),
    )

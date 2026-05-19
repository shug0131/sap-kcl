from auto_sap.classes.template_class import Template
from auto_sap.classes.prompt_register_class import PromptRegister

from auto_sap.prompts import prompts_06 as prompts_file
from importlib.resources import files

import time 

# Currently reasoning effort only applies to OpenAI models
# Default reasoning is used for claude which is High
# To support prompt caching, claude must use the same reasoning for all prompts


#reasoning_effort ="high", "medium", or "low", "low"
# verbosity = "high", "medium", or "low"
#PromptRegister(variable, prompt_function, reasoning_effort, verbosity)
prompt_tasks = [
    PromptRegister("title", "low","low"),
    PromptRegister("trial_acronym", "low","low"),
    PromptRegister("isrctn_number", "low","low"),
    PromptRegister("protocol_version_date", "low", "low"),
    PromptRegister("name_of_cheif_investigator", "low","low"),
    PromptRegister("senior_statistician", "low","low"),
    PromptRegister("trial_statistician", "low","low"),
    PromptRegister("description_of_trial", "medium","low"),
    PromptRegister("investigators", "low","low"),
    PromptRegister("trial_manager", "low","low"),
    PromptRegister("trial_statisticians", "low","low"),
    PromptRegister("health_economist", "low","low"),
    PromptRegister("primary_objectives", "low","low"),
    PromptRegister("secondary_objectives", "low","low"), 
    PromptRegister("trial_design", "low","low"),
    PromptRegister("randomisation_method", "low","low"),
    PromptRegister("randomisation_implementation", "low","low"),
    PromptRegister("duration_of_treatment", "low","low"),
    PromptRegister("follow_up_timepoints", "low","low"),
    PromptRegister("visit_windows", "low","low"),
    PromptRegister("data_collection_procedures", "low","low"), 
    PromptRegister("inclusion_criteria", "low","low"),
    PromptRegister("exclusion_criteria", "low","low"), # end of first section - trial design
    PromptRegister("primary_outcome_measures", "medium","low"),
    PromptRegister("secondary_outcome_measures", "medium","low"),
    PromptRegister("mediator_of_treatment", "low","low"),
    PromptRegister("moderator_of_treatment", "low","low"), 
    PromptRegister("process_indicators", "low","low"),
    PromptRegister("adverse_events", "low","low"),
    #PromptRegister("only_baseline_measures", "low","low"),
    #PromptRegister("additional_follow_up_measures", "low","low"),
    PromptRegister("sample_size", "low","low"),
    PromptRegister("timing_of_analysis", "low","low"),
    #PromptRegister("screening_recruitment_consort", "low","low"),
    #PromptRegister("treatment_compliance_definitition", prompts_file.generate_treatment_compliance_definitition_prompt,"low","low"),
    PromptRegister("adherence_to_treatment", "low","low"),
    #PromptRegister("descriptive_statistics", "low","low"),
    PromptRegister("descriptive_of_intervention", "low","low"),
    PromptRegister("descriptive_concomitant_medications", "low","low"),
    PromptRegister("visit_window_deviation", "low","low"), # end of second section - outcomes and descriptive analysis
    PromptRegister("primary_estimand", "low","low"),
    PromptRegister("estimand_population","low","low"),
    PromptRegister("estimand_endpoint","low","low"),
    PromptRegister("estimand_tcond","low","low"),  
    PromptRegister("estimand_popsum","low","low"),
    PromptRegister("estimand_intercurrent","medium","low"),             
    #PromptRegister("confidence_interval_p_value", "low","low"),
    PromptRegister("primary_analysis_model", "low","low"),
    PromptRegister("intercurrent_events_and_analysis", "low","low"), 
    #PromptRegister("secondary_estimands", "low","low"),
    PromptRegister("secondary_analysis", "low","low"),
    #PromptRegister("time_points", "low","low"),  # end of third section - main analysis
    #PromptRegister("stratification_and_clustering", "low","low"),
    PromptRegister("missing_items_in_scales", "low","low"),
    #PromptRegister("missing_baseline_data", "low","low"),
    PromptRegister("missing_data_sensitivity_analysis", "low","low"),
    PromptRegister("multiple_comparisons", "low","low"),
    PromptRegister("analysis_for_noncompliance","low","low"),
    PromptRegister("model_assumption_checks", "low","low"),
    PromptRegister("other_sensitivity_analysis", "low","low"),
    PromptRegister("subgroup_analysis", "low","low"),
    #PromptRegister("any_additional_exploratory_analysis", "low","low"),
    PromptRegister("any_exploratory_mediator_and_moderator_analysis", "low","low"),
    PromptRegister("interim_analysis", "low","low"), # end of final section - other bits
    PromptRegister("table_outcomes", "medium","low"),
]


def generate_template(template_path, template_name):
    template = Template(
        template_path = template_path,
        system_message_function=prompts_file.system_message, 
        prompt_register=prompt_tasks,
        prompts_dictionary = prompts_file.PROMPTS_DICTIONARY,
        template_name = "sapai_kcl_template_v0.2_clean.docx", 
        prompts_name = "v6, 04/12/2025"
    )

    return template

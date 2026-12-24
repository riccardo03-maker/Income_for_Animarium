#!/usr/bin/python
# -*- coding: utf-8 -*-

__author__=['Riccardo Grandicelli']
__email__=['riccardograndicelli03@gmail.com']

'''
This script is used to select the variables from the EU-SILC dataset that are useful to assign income to the synthetic individuals of Animarium.
For each EU-SILC dataset of interest (for now, only the publicly available data of 2013), we define a Python dictionary where the keys are
the useful variables as they are named in the EU-SILC dataset, and the values are the more explicative titles that will be used for those
variables in the final transformed dataset.

These dictionaries will be imported from other scripts during data preprocessing.
'''

public_eu_silc_variables_2013 = {"DB030": "Household_ID", "DB040": "Region", 
                                "RB030": "Personal_ID", "RB080": "Year", "RB090": "Sex", "RB210": "Occupation",
                                "PB030": "Personal_ID", "PB220A": "Citizenship", "PE040": "Education", "PB190": "Marital_status",
                                "PY010G": "Employee_income_cash", "PY021G": "Company_car", "PY050G": "Self_employment_income", 
                                "PY080G": "Individual_pension_plans", "PY090G": "Unemployment_benefits", 
                                "PY100G": "Old_age_benefits", "PY110G": "Survivor_benefits", "PY120G": "Sickness_benefits", 
                                "PY130G": "Disability_benefits", "PY140G": "Education_allowances",
                                "HB030": "Household_ID", "HY040G": "Income_property_land", "HY050G": "Family_children_allowances", "HY060G": "Social_exclusion", 
                                "HY070G": "Housing_allowances", "HY080G": "Inter-household_cash_transfer", "HY090G": "Capital_investments",  
                                "HY110G": "Under_16_age_income", "HY010": "Total_household_income"}
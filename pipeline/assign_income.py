#!/usr/bin/python
# -*- coding: utf-8 -*-

from data_transformation.prepare_data import prepare_animarium
import pandas as pd
from data_transformation.income_variables import public_eu_silc_variables_2013

__author__=['Riccardo Grandicelli']
__email__=['riccardograndicelli03@gmail.com']


def assign_personal_income_components(animarium_dataset: pd.DataFrame, survey_dataset: pd.DataFrame) -> pd.DataFrame:
    '''
    Assigns data about personal income to the synthetic individuals of Animarium.

    This function implements a machine learning pipeline to predict whether a certain income component is present or absent in 
    an individual, using anagraphic variables (age, sex, occupation, citizenship, education, marital status) as predictors.
    For each income component, a logistic regression is implemented, using as input features the six main anagraphic variables,
    plus all the income components already assigned, while the output target can be either 0 (meaning that income component is absent
    in that individual) or 1 (meaning that income component is present instead). The logistic regression is trained on survey data
    (EU-SILC), and then used to generate the personal income of Animarium individuals.

    Parameters
    ----------
        animarium_dataset: pd.DataFrame
            The dataset of synthetic individuals for one municipality in the Animarium population, previously transformed using
            the `prepare_animarium` function.
        survey_dataset: pd.DataFrame
            The survey dataset with income data (can be the EU-SILC dataset, for example), previously transformed using the 
            `prepare_eu_silc` function.
    Returns
    -------
        animarium_dataset: pd.DataFrame
            The input Animarium dataset, enriched with data about personal income.
    '''
    #select all personal income variables (those starting with "PY" in the original EU-SILC dataset)
    personal_income_variables = [public_eu_silc_variables_2013['key'] for key in public_eu_silc_variables_2013.keys() if key[:2] == "PY"]
    main_anagraphic_attributes = ['Age', 'Sex', 'Citizenship', 'Occupation', 'Education', 'Marital_status']

    for k, income_variable in enumerate(personal_income_variables):
        #the predictors for each income component are the six main anagraphic attributes, plus all income components already assigned
        predictors_list = main_anagraphic_attributes + personal_income_variables[:k]


if(__name__ == '__main__'):
    pass
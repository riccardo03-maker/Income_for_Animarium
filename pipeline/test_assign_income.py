#!/usr/bin/python
# -*- coding: utf-8 -*-

from assign_income import assign_personal_income_components
from data_transformation.prepare_data import prepare_animarium
import pandas as pd
import numpy as np

__author__=['Riccardo Grandicelli']
__email__=['riccardograndicelli03@gmail.com']


def test_personal_income_components():
    '''
    Test that the predicted value of each income component for the individuals in the Animarium dataset is equal to either 0 or 1.

    GIVEN: I am assigning the personal income components to the synthetic individuals of one municipality in Animarium.
    WHEN: I obtain the Animarium dataset enriched with the income components obtained through the machine learning pipeline.
    THEN: all predicted income components are either 0 or 1 (since the machine learning pipeline only predicts whether a certain
    income component is present or absent in a certain individual).
    '''
    eu_silc_dataset = pd.read_csv("pipeline/data_transformation/transformed_data/eu_silc_transformed.csv")
    animarium_dataset = prepare_animarium(municipality = '037006')

    #copy the Animarium dataset, otherwise it will be modified by the function, and we need also the original dataset
    personal_income_animarium = animarium_dataset.copy()

    personal_income_animarium = assign_personal_income_components(personal_income_animarium, eu_silc_dataset)
    #select only the columns corresponding to the new assigned personal income variables
    income_components = personal_income_animarium[[column for column in personal_income_animarium.columns if column not in animarium_dataset.columns]]
    income_components = income_components.to_numpy(dtype = np.int32)

    unique_values = np.unique(income_components)
    assert(len(unique_values) == 2)
    assert(0 in unique_values)
    assert(1 in unique_values)
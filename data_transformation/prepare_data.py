#!/usr/bin/python
# -*- coding: utf-8 -*-

import pandas as pd
from income_variables import public_eu_silc_variables_2013

__author__=['Riccardo Grandicelli']
__email__=['riccardograndicelli03@gmail.com']


household_register_path = "./raw_data/eu_silc/IT_2013d_EUSILC.csv"
personal_register_path = "./raw_data/eu_silc/IT_2013r_EUSILC.csv"
household_data_path = "./raw_data/eu_silc/IT_2013h_EUSILC.csv"
personal_data_path = "./raw_data/eu_silc/IT_2013p_EUSILC.csv"


def prepare_eu_silc():
    '''
    Transform EU-SILC data, removing all the individuals that do not come from Emilia-Romagna, and keeping only the attributes
    useful to predict and calculate income of individuals.

    The attributes kept after the transformation are those corresponding to the six attributes in the first ring of Animarium
    (age, sex, occupation, citizenship, education, marital status), the household to which each individual belongs, and all the
    attributes that contribute to the total income (...).

    The transformed EU-SILC data are saved as a CSV file in the `data` folder.
    '''
    #load four EU-SILC datasets
    household_register = pd.read_csv(household_register_path)
    personal_register = pd.read_csv(personal_register_path)
    household_data = pd.read_csv(household_data_path)
    personal_data = pd.read_csv(personal_data_path)

    #divide the list of interesting variables based on which one of the four datasets they belong to
    variables_list = list(public_eu_silc_variables_2013.keys())
    household_register_variables = [variable for variable in variables_list if variable[0] == "D"]
    personal_register_variables = [variable for variable in variables_list if variable[0] == "R"]
    household_data_variables = [variable for variable in variables_list if variable[0] == "H"]
    personal_data_variables = [variable for variable in variables_list if variable[0] == "P"]
    
    #filter the datasets, keeping only the interesting variables.
    household_register = household_register[household_register_variables]
    personal_register = personal_register[personal_register_variables]
    household_data = household_data[household_data_variables]
    personal_data = personal_data[personal_data_variables]

    #give new explicative names to the selected variables, by first creating a smaller dictionary for each dataset, and then
    #assigning the names using these dictionaries
    household_register_variable_names = {variable: public_eu_silc_variables_2013[variable] for variable in household_register_variables}
    personal_register_variable_names = {variable: public_eu_silc_variables_2013[variable] for variable in personal_register_variables}
    household_data_variable_names = {variable: public_eu_silc_variables_2013[variable] for variable in household_data_variables}
    personal_data_variable_names = {variable: public_eu_silc_variables_2013[variable] for variable in personal_data_variables}
    household_register.rename(columns = household_register_variable_names, inplace = True)
    personal_register.rename(columns = personal_register_variable_names, inplace = True)
    household_data.rename(columns = household_data_variable_names, inplace = True)
    personal_data.rename(columns = personal_data_variable_names, inplace = True)

    #personal ID is just household ID, plus one digit that identifies each person inside a household. So to find the household ID
    #from the personal one we just have to remove the last digit (there are no households with 10 or more members, so household and
    #personal ID always differ by one digit only)
    personal_register = personal_register.assign(Household_ID = personal_register['Personal_ID'] // 10)

    #join personal and household registers by household ID, then join the other two datasets by personal ID
    transformed_eu_silc = pd.merge(personal_register, household_register, on = "Household_ID", how = "left")
    transformed_eu_silc = pd.merge(transformed_eu_silc, personal_data, on = "Personal_ID", how = "left")
    transformed_eu_silc = pd.merge(transformed_eu_silc, household_data, on = "Household_ID", how = "left")


    #keep only households in the Emilia-Romagna region
    transformed_eu_silc = transformed_eu_silc.query('Region == "ITH5"')

    #save the final dataset in the transformed_data folder, in the CSV format
    transformed_eu_silc.to_csv("./data_transformation/transformed_data/eu_silc_transformed.csv")


if(__name__ == '__main__'):
    prepare_eu_silc()
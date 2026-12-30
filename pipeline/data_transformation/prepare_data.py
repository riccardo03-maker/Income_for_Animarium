#!/usr/bin/python
# -*- coding: utf-8 -*-

import pandas as pd
from .income_variables import public_eu_silc_variables_2013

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
    attributes that contribute to the total income.

    Then, the six main predictors of income (age, sex, occupation, citizenship, education, marital status) are transformed so that
    they can take the values listed in the `README.md` file contained in this folder.

    The transformed EU-SILC data are saved as a CSV file in the `transformed_data` folder.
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

    #calculate age by subtracting from year of the data (2013) the year of birth of the synthetic individual
    transformed_eu_silc = transformed_eu_silc.assign(Age = 2013 - transformed_eu_silc['Year'])

    #change the possible values of the other five main variables (sex, citizenship, education, marital status and occupation)
    transformed_eu_silc["Citizenship"] = transformed_eu_silc["Citizenship"].replace({"IT": 1, "EU": 2, "Other": 2})
    transformed_eu_silc["Education"] = transformed_eu_silc["Education"].replace({5: 4, 6: 5})
    transformed_eu_silc["Marital_status"] = transformed_eu_silc["Marital_status"].replace({3: 2, 4: 3, 5: 4})

    #fill all NA values with -1
    transformed_eu_silc = transformed_eu_silc.fillna(-1)

    #save the final dataset in the transformed_data folder, in the CSV format
    transformed_eu_silc.to_csv("./data_transformation/transformed_data/eu_silc_transformed.csv")


def prepare_animarium(municipality: str) -> pd.DataFrame:
    '''
    Transforms the Animarium data relative to the individuals located in the municipality given as input.

    This function creates a new columns in the Animarium dataset that joins section and nucleus, i.e. the two attributes
    that uniquely identify the household to which the individuals belong.

    Then, the six main predictors of income (age, sex, occupation, citizenship, education, marital status) are transformed so that
    they can take the values listed in the `README.md` file contained in this folder.

    Parameters
    ----------
        municipality: str
            The ISTAT code of the Emilia-Romagna municipality whose synthetic individuals' data have to be transformed.
    Returns
    -------
        transformed_dataset: pd.DataFrame
            The transformed dataset relative to the synthetic individuals of the chosen municipality. 
    '''
    #read the parquet file
    animarium_data_path = "./raw_data/animarium/comuni/" + municipality + "/pop.parquet"
    animarium_data = pd.read_parquet(animarium_data_path)

    #join section and nucleus in a new column. Since nucleus is an integer and section a string, nucleus must be converted to
    #string before joining it with the section
    animarium_data['nucleo'] = animarium_data['nucleo'].apply(str)
    animarium_data = animarium_data.assign(Household = animarium_data["sezione"] + animarium_data["nucleo"])

    #create new columns for the six main income predictors, with values that match the values used in the EU-SILC dataset
    animarium_data = animarium_data.assign(Age = animarium_data['eta_anni'])
    animarium_data = animarium_data.assign(Sex = animarium_data['sesso'].replace({"M": 1, "F": 2}))
    animarium_data = animarium_data.assign(Citizenship = animarium_data['cittadinanza'].replace({"ITL": 1, "FRG": 2}))
    animarium_data = animarium_data.assign(Occupation = animarium_data['condizione'].replace({"occupato": 1, "casalinga": 2, 
                                        "in_cerca": 2, "studente": 2, "non_applicabile": 2, "percettore_pensioni": 3, "altra_condizione": 4}))
    #here "non_applicabile" means the individual has less than 15 years: for our purpose we consider him as unemployed, but of course
    #we will not give a personal income to individuals with less than 15 years
    animarium_data = animarium_data.assign(Education = animarium_data['istruzione'].replace({"nessun_titolo": 0, "elementare": 1,
                                        "media": 2, "diploma": 3, "laurea_o_its": 4, "post_laurea": 5}))
    animarium_data = animarium_data.assign(Marital_status = animarium_data['stato_civile'].replace({"celibe_nubile": 1, "coniugato_unito": 2,
                                            "vedovo": 3, "divorziato_sciolto": 4}))
    
    return animarium_data


if(__name__ == '__main__'):
    prepare_eu_silc()
    #prepare_animarium(municipality="037006").to_csv("./prova.csv")
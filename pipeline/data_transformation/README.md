# Data preprocessing

This folder contains the Python scripts to preprocess both Animarium and EU-SILC data before applying the algorithm to assign incomes.

## Predictors for income

The main predictors for income of each individual are given by six cathegorical attributes, which are the main attributes characterizing the synthetic population of Animarium (those assigned using the maximum entropy principle): sex, age, citizenship, occupation, education and marital status. After preprocessing, these attributes can take the values listed below:

* **Sex**: 1 (male), 2 (female).
* **Age**: this is the only variable which is not cathegorical, it can take potentially any integer value from 0 to the age of the oldest person in the dataset.
* **Citizenship**: 1 (Italian), 2 (foreigner).
* **Occupation**: 1 (employed), 2 (unemployed: includes people looking for a job, but also students and homemakers), 3 (pension recipient), 4 (other).
* **Education**: 0 (no title), 1 (primary), 2 (lower secondary), 3 (upper secondary diploma), 4 (bachelor degree, master degree or its), 5 (postgraduate, for example PhD).
* **Marital status**: 1 (never married), 2 (officially married, so both married or separated), 3 (widowed), 4 (divorced).

All these variables can also take the value -1 in the EU-SILC dataset, meaning that for a certain individual information about that variable was not available.
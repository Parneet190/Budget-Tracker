# Welecome to the Budget Tracker
## This is the guide on how to use Budget Tracker.

#### Budget Tracker is a terminal version of web-app right now under development. It have basic functionality.

### Pre-requisite:
* Python should be installed on computer
* Pandas should be installed on computer


### How to run it: 
* Type python main.py in terminal open in the code directory
* Please put all the files in one folder. Right now only necessary files are main.py, logo.py and base.py

### Features of The Tracker

* Adding Income: User can add income
* Adding Expense: User can add expenses
* Calculate Budget: User can calculate Budget
* Load data from CSV file: Can load a data from CSv file.
Note: For loading data into csv file user needs to follow a certain template for adding data using csv. Otherwise error would be thrown by python. The template file is in data folder named data_csv.csv.

* Load data from Json file: default path data/save_files/saves.json
* Saving data into JSOn file: default path data/save_files/saves.json


#### Loading data from csv and json right now assign data on top of the existing data in the income_expenses.

#### Data can be saved in json after doing adding anything.


#### This version is pretty barebones right now and does not handle errors very well. While some of the error correction is implemented It is still not fully developed web-app and right now I only implemented terminal version of what the app can do.
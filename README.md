Api Automation using python Request module

behave 

behave --format plain --no-capture
behave .\features\booksAPI_scenarioOutline.feature --format plain --no-capture
behave  --format plain --no-capture --tags=regression
behave --no-capture -f allure_behave.formatter:AllureFormatter -o AllureReports # this will generate json files.
download allure command line server
command -> allure server %project path%



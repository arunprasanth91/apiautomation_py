Api Automation using python Request module

behave
installation - pip install allure-behave
To generate raw data for allure report - behave -f allure_behave.formatter:AllureFormatter -o allure-results
-f allure_behave.formatter:AllureFormatter: Tells Behave to use the Allure reporter.
-o allure-results: Specifies the output directory for the raw result files.
Or, instead of typing long command we can create ini file and do following:
[behave]
format = allure_behave.formatter:AllureFormatter
outfiles = allure-results
To generate allure report - allure serve allure-results

behave commands: 

behave --format plain --no-capture
behave .\features\booksAPI_scenarioOutline.feature --format plain --no-capture
behave  --format plain --no-capture --tags=@regression
behave  --format plain --no-capture --tags=" not @regression"
behave --tags="@smoke and @login"
behave features/your_file.feature --name "Scenario Title" 

How to track dependencies in python project 

1. create virtual env - python -m venv myvenv
2. Activate the venv - cd myvenv/Scritps activate
3. install required libraries using pip 
4. create requirements.txt containing all the dependencies - pip freeze > requirememts.txt
5. To install all the dependencies on another machine - pip install -r requirements.txt

Basic Auth: Use auth=('username', 'password').
Bearer Tokens: Pass the token in the headers: headers={'Authorization': 'Bearer <token>'}.
OAuth: Use specialized libraries like Requests-OAuthlib.



STICKY NOTES APPLICATION

A Django application that allows users to create, view, edit and delete sticky notes.

Developed as part of the HyperionDev Software Engineering Bootcamp.

HOW TO RUN THE APPLICATION

Open a terminal in the folder containing manage.py.

1. Create a virtual environment:
   python -m venv .venv

2. Activate the virtual environment:
   .\.venv\Scripts\Activate.ps1

3. Install dependencies:
   python -m pip install -r requirements.txt

4. Apply database migrations:
   python manage.py migrate

5. Collect static files:
   python manage.py collectstatic --noinput

6. Start the server:
   python manage.py runserver

7. Open http://127.0.0.1:8000/ in your browser.

DATABASE

All notes are automatically saved in db.sqlite3. If the database is missing, the migration command creates a new one.

STOPPING THE SERVER

Press Ctrl + C in the terminal.


TESTING

The sticky notes application was tested using Django's built-in
testing framework and manual testing.

AUTOMATED TESTING

A total of 11 automated tests were designed and implemented
in tests.py. These tests are divided into three categories:

Model Testing:
- Checks that sticky notes can be created with the correct data.

Form Testing:
- Checks that valid information is accepted.
- Checks that empty fields are rejected.
- Checks the maximum title length of 30 characters.
- Checks the maximum content length of 200 characters.

View Testing:
- Checks that saved notes are displayed.
- Checks that notes can be created, updated and deleted.
- Checks that invalid notes are not saved.
- Checks that notes are not deleted without confirmation.

The tests cover the main CRUD operations and input validation.
Both valid and invalid inputs were tested to help identify
unexpected behaviour.

HOW TO RUN THE TESTS

Open a terminal in the directory containing manage.py and run:

python manage.py test note_manager -v 2

AUTOMATED TEST RESULTS

Total tests: 11
Passed: 11
Failed: 0
Errors: 0

All automated tests passed successfully.

The detailed results are available in automated_test_results.txt.

MANUAL TESTING

Manual testing was performed through the browser to check
the application's functionality, appearance and usability.

Test                         Result
-----------------------------------
Homepage                     PASS
Visual appearance            PASS
Create note                  PASS
Read notes                   PASS
Update note                  PASS
Delete note                  PASS
Cancel editing               PASS
Delete confirmation          PASS
Cancel deletion              PASS
Required field validation    PASS
Title character limit        PASS
Content character limit      PASS
Data persistence             PASS
Note count                   PASS
Navigation                   PASS

CONCLUSION

Automated and manual testing were used together to verify
the core functionality of the application.

Automated testing checked the models, forms and views,
while manual testing checked the user interface and
interactions within the browser.

All tested functionality worked as expected.

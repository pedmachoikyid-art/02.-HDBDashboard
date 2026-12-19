HDB Resale Price Dashboard - how to run it
==========================================

Your app folder is: C:\pythoncourse\apps\02-HDBDashboard

1. Open Command Prompt and switch on your virtual environment by typing exactly
   this one word, then press Enter (it works from any folder):

       activate

   Check that (venv_py312) shows at the start of the line. Do this BEFORE
   installing or running anything.

2. Open File Explorer and unzip HDB_Resale_Price_Dashboard.zip so that app.py,
   requirements.txt and README.txt are directly inside:

       C:\pythoncourse\apps\02-HDBDashboard

3. Check that your data file hdb_data_fromJan2017onwards.csv is also inside
   C:\pythoncourse\apps\02-HDBDashboard (next to app.py). It is not in the zip.

4. In the same Command Prompt (still showing (venv_py312)), go to the app folder:

       cd /d C:\pythoncourse\apps\02-HDBDashboard

5. Install the packages (inside venv_py312):

       python -m pip install -r requirements.txt

6. Run the app:

       python -m streamlit run app.py

7. Your browser opens the dashboard (or go to http://localhost:8501).
   To stop the app, click the Command Prompt window and press Ctrl+C.

Publishing on Streamlit Community Cloud: upload app.py, requirements.txt and
hdb_data_fromJan2017onwards.csv to the same folder of a GitHub repository.

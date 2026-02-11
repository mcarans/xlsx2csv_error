virtualenv venv
source venv/bin/activate
pip install xlsx2csv==0.8.6
xlsx2csv -n "INFORM Risk 2024 (a-z)" test.xlsx test_0.8.6.csv
pip install xlsx2csv==0.8.4
xlsx2csv -n "INFORM Risk 2024 (a-z)"  test.xlsx test_0.8.4.csv
python3 run.py

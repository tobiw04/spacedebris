import jdk4py
import orekit_jpype
import os

if not os.environ.get("JAVA_HOME"):
  os.environ["JAVA_HOME"] = str(jdk4py.JAVA_HOME)
orekit_jpype.initVM()

from orekit_jpype.pyhelpers import setup_orekit_data
setup_orekit_data(from_pip_library=True)

from datetime import datetime
from orekit_jpype.pyhelpers import datetime_to_absolutedate, absolutedate_to_datetime

py_date = datetime(2025, 10, 8, 9, 0, 0)
orekit_date = datetime_to_absolutedate(py_date)
py_date_again = absolutedate_to_datetime(orekit_date)
print(py_date, "\n", orekit_date, "\n", py_date_again)
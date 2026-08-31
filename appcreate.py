import os
import sys
import logging

logging.basicConfig(level=logging.DEBUG,handlers=[logging.FileHandler('logs.log', 'a', 'utf-8')],format="%(asctime)s %(levelname)s %(message)s %(process)d",datefmt="[%Y-%M-%D]->%H:%M:%S")
if os.path.exists("manage.py"):
    for i in sys.argv:
        if i != sys.argv[0]:
            os.system("python manage.py startapp {}".format(i))
            logging.debug("Added {}".format(i))
print("Done!")    
import schedule
import time
from scripts.run_agent import run

schedule.every().friday.at("10:00").do(run)

while True:
    schedule.run_pending()
    time.sleep(60)
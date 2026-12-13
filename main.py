from datetime import datetime
from core.brain import ask_brain
from interface.cli import run_cli
def handle_command(command: str)->str:
    text=command.lower().strip()
    if "time" in text:
        return f"The current time is {datetime.now().strftime('%I:%M %p')}."
    if "date" in text or "today" in text:
        return f"Today's date is {datetime.now().strftime('%d %B %Y')}."
    return ask_brain(command)
if __name__=="__main__":
    run_cli(handle_command)

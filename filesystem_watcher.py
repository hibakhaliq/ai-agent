from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from pathlib import Path
import time
import shutil

VAULT = Path("C:/AI_Employee_Vault")  # Use absolute path for safety
INBOX = VAULT / "Inbox"
NEEDS = VAULT / "Needs_Action"

# Make sure folders exist
INBOX.mkdir(parents=True, exist_ok=True)
NEEDS.mkdir(parents=True, exist_ok=True)

class Handler(FileSystemEventHandler):
    def on_created(self, event):
        if event.is_directory:
            return
        src = Path(event.src_path)
        dest = NEEDS / src.name
        shutil.move(src, dest)
        print(f"📂 Moved {src.name} to Needs_Action")

observer = Observer()
observer.schedule(Handler(), path=str(INBOX), recursive=False)
observer.start()

print("📡 Filesystem Watcher running... Drop files in Inbox!")

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    observer.stop()

observer.join()
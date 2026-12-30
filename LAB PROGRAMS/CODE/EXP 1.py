import os
import time
from datetime import datetime
filename = "evidence.txt"
with open(filename, "w") as file:
    file.write("This is a sample digital evidence file.")
print("LOCARD'S EXCHANGE PRINCIPLE")
print("---------------------------")
def display_metadata(filename):
    stats = os.stat(filename)
    print("\nFile Name:", filename)
    print("File Size:", stats.st_size, "bytes")
    print("Last Access Time:",
          datetime.fromtimestamp(stats.st_atime))
    print("Last Modification Time:",
          datetime.fromtimestamp(stats.st_mtime))
    if hasattr(stats, "st_birthtime"):
        print("Creation Time:",datetime.fromtimestamp(stats.st_birthtime))
    else:
       print("Creation Time: Not directly available")
print("\nOriginal File Metadata:")
display_metadata(filename)
time.sleep(2)
with open(filename, "a") as file:
    file.write("\nA new interaction has occurred.")
print("\nUpdated File Metadata:")
display_metadata(filename)
print("\nForensic Observation:")
print("The file modification timestamp changed.")
print("This provides a digital trace of file interaction.")

# Nandito Ako

import time
import sys

lyrics = [
   ("EVERYBODY SING", 1),
   ("Nandito Ako", 2),
   ("Umiibig sa'yo", 2),
   ("Kahit na", 2),
   ("Nagdurugo ang puso", 2),
   ("At kung sakaling", 2),
   ("Iwanan ka nya", 2.5),
   ("Wag kang mag-alala", 2),
   ("May nagmamahal sa'yo", 1.5),
   ("Nandito Ako", 2),
]

def type_text(text, char_delay=0.07):
    for c in text:
        sys.stdout.write(c)
        sys.stdout.flush()
        time.sleep(char_delay)
    print()
    
print (" Nandito Ako \n")

for line, duration in lyrics:
    type_text(line, char_delay=0.07)
    time.sleep(duration)

#!/usr/bin/env python3
"""Generate the Capstone 1 provided message set (fully synthetic).

Every message was written for this course as a fictional support-inbox
text. No real message, person or organisation contributed data. The
list below is the dataset: this script writes it to messages.csv in a
fixed shuffled order (seed 20261220), so the published set reproduces
byte for byte. Class balance: 24 routine, 16 escalate, 40 total.
"""
import csv
import pathlib
import random

SEED = 20261220
OUT = pathlib.Path(__file__).resolve().parent / "messages.csv"

# (text, true_class) - fictional messages, written for this course.
MESSAGES = [
    # --- routine (24) ---
    ("The newsletter goes out on Friday and I need the draft by Thursday morning please.", "routine"),
    ("Can we move the team meeting to Tuesday because the big room is booked on Monday?", "routine"),
    ("The printer on the third floor is out of toner again and the spare box is empty.", "routine"),
    ("I would like to swap my holiday dates in August for the first two weeks of September.", "routine"),
    ("We are collecting for a birthday cake for the office manager next week.", "routine"),
    ("My parking permit expires at the end of the month and I need the renewal form.", "routine"),
    ("The lunch order for the workshop needs one more vegetarian option added.", "routine"),
    ("Please purchase more stationery for the supply cupboard, we are out of notebooks.", "routine"),
    ("The holiday rota for December is on the shared board if anyone wants a swap.", "routine"),
    ("Can someone check the seating plan for the new starters joining on Monday?", "routine"),
    ("The coffee machine by the lift needs a service visit booked this month.", "routine"),
    ("I cannot find the form for booking the training room for our session.", "routine"),
    ("Our team sends the newsletter to the whole branch every second Friday.", "routine"),
    ("The fire drill is at eleven on Wednesday and everyone should use the back stairs.", "routine"),
    ("Please tell the cleaning team that the meeting room needs chairs for twenty people.", "routine"),
    ("I would like to begin the online course in spreadsheet skills next month.", "routine"),
    ("The book club meets at lunch on Thursday to finish the current novel.", "routine"),
    ("Can I get access to the meeting room early on Friday to set up the projector?", "routine"),
    ("The cycle scheme form needs a manager signature before the end of the week.", "routine"),
    ("We need a large table for the workshop and six extra chairs from storage.", "routine"),
    ("My payslip query is about the overtime hours shown for last month.", "routine"),
    ("The office move means our team gets the desks near the window from July.", "routine"),
    ("Please check whether the training session on Friday still has spare places.", "routine"),
    ("The printer contract finishes in March and we should ask for renewal prices.", "routine"),
    # --- escalate (16) ---
    ("Password reset please, my password no longer works and I cannot sign in at all.", "escalate"),
    ("My account is locked after too many sign in attempts and I cannot start work.", "escalate"),
    ("Suspicious login alert on my account from a country I have never visited, please check it today.", "escalate"),
    ("Security code not arriving, the code for my sign in never reaches my phone.", "escalate"),
    ("Phishing email received this morning asking me to verify my bank details through a link.", "escalate"),
    ("Password changed by someone else, I did not ask for this change and now I am shut out.", "escalate"),
    ("Malware warning on my laptop screen says my files will be deleted unless I pay today.", "escalate"),
    ("My vpn certificate expired overnight and the vpn will not connect from home.", "escalate"),
    ("Unauthorised payment request appeared in the finance queue using my login details.", "escalate"),
    ("Locked out since this morning, my account shows disabled and the help desk is closed.", "escalate"),
    ("Please reset my password, the self service page rejects my current one every time.", "escalate"),
    ("Phishing message received on the team chat asking for gift card codes.", "escalate"),
    ("The security team flagged my login as suspicious and froze my account pending review.", "escalate"),
    ("Password for the archive system needs a reset after the update last night, the whole team is shut out.", "escalate"),
    ("Thanks for sorting the room booking yesterday. My password has stopped working since this morning and my account is now locked.", "escalate"),
    ("Breach notice from our payment provider says card details may have been taken last week.", "escalate"),
]


def main():
    rows = list(MESSAGES)
    rng = random.Random(SEED)
    rng.shuffle(rows)
    with open(OUT, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["id", "text", "true_class"])
        for i, (text, label) in enumerate(rows, 1):
            w.writerow([f"M{i:02d}", text, label])
    print(f"wrote {len(rows)} rows to {OUT.name} (seed {SEED})")


if __name__ == "__main__":
    main()

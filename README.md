# Information requests at a made-up school

A mum rings the school and says "I want to see whatever you wrote down about it". She does not know it, and whoever picked up the phone might not know it either, but she has just made a legal request and the school has a month to answer. There are other children's names in that file. Somebody has to work out what she can have, take the rest out properly and write back like a human being.

So I made up a school, Marram Bank, and 10 requests, and I answered all of them.

[register.csv](register.csv) has all 10 with their deadlines. Each one has a folder in [requests](requests) with what was asked, what I decided, the rule I used and the reply I would send. There is a [one page guide](staff_guide.md) for the staff as well.

## The ones I found hard

**[A 16 year old says no](requests/04-a-mum-asks-and-her-daughter-says-no/case.md).** Her mum wants her messages to the school counsellor. The answer is no, that part was easy. But if my letter says "Niamh does not want you to see these" then I have just told her mum something private, and Niamh has to go home to that.

**[Notes that could get a child hurt](requests/10-when-sharing-could-hurt-a-child/case.md).** I cannot write "here is everything", because that is a lie. I cannot write "we are holding back the safeguarding notes" either. So what do you say that is true and does not give it away?

**[A reporter asking about exclusions](requests/06-a-reporter-asks-about-exclusions/case.md).** The numbers were 6, 1 and 2, and in a small place everybody knows who the 1 is. I took out the total too, because anybody can subtract.

## The three clocks

There are three different deadlines and they do not run the same way. A person asking about themselves gets one calendar month, and school holidays count. A parent asking for the school record gets 15 school days, and holidays do not. A freedom of information request gets 20 school days, or 60 working days if that comes first. `deadlines.py` works them out and the tests check it over Christmas, half term and the end of January, which is where people get caught.

All 10 were answered in time. I made up the answer dates as well as the requests, so that shows I can work out the clock. It does not show I could keep up with a busy office.

## Taking names out

A black box drawn on top of a name does not remove the name. You can often still copy it out from underneath. So `redact.py` takes the words out first and then makes the PDF, and a test reads every PDF back and checks the names are gone. Every box is the same length too, because a box exactly as wide as a name is a clue.

Names are the easy part. "His cousin in Year 5" had to go as well, and no computer told me that.

## Before you copy any of this

I am not a lawyer. The rules are from the Information Commissioner's Office and gov.uk, for England, as I read them in December 2026, and some of them were changing because of the Data (Use and Access) Act 2025. The links are in each case. The school, the people and the term dates are invented, and a real school should put its own dates in and ask its data protection officer.

## Run it

```bash
pip install reportlab pytest
python redact.py          # makes the redacted PDFs again
python -m pytest          # needs pdftotext, which comes with poppler
```

Written by Clovers Akitoye with AI-assisted research, drafting and code.

"""Your Fridge Light Saw Everything at 3 A.M. — one line, <=160 chars.

Candidates drafted and critiqued against the four beats (concrete leftover,
mumbled excuse, who gets blamed at breakfast, turn on the last clause):

1. Cold lasagna / "just evening it out" / blame husband / he said it at 2
   with the other fork. Warm and classic, but lasagna+evening-out is the
   most obvious pairing in the field; likely crowded.
2. Sister's chicken tikka labelled DO NOT TOUCH / "just checking it's not
   off" / blame Milo the cat / he can't read, you just did. Sharp, but the
   turn is a logic joke; the judge brief warns wordplay for its own sake.
3. Last slice of Dad's birthday cake, name in icing / "just tidying the
   letters" / blame brother / he tidied the D at midnight. Concrete image,
   an excuse you can hear mid-bite, blame on a person, and the last clause
   reveals the light watched an earlier crime too. Strongest.
4. Thanksgiving turkey leg saved for sandwiches / "just trimming the skin"
   / blame Uncle Ray / Ray drove home Tuesday. Good impossible-blame turn,
   but seasonal and the excuse is weaker than 3's.
5. Cold pepperoni pizza / "one bite so the box closes" / blame roommate
   Jake / Jake left the note on the box. Excuse is funny, turn is muddy.
6. Grandmother's tiramisu / "levelling the top" / blame sister / she
   levelled it at 1. Same shape as 3 but a vaguer image than icing letters.
7. Mom's Sunday chicken curry / "tasting if it's still good" / blame the
   dog / dog was shut in the yard. Blame-the-dog is the default move.
8. Half a rotisserie chicken / "it'll only go to waste" / blame Dad / Dad
   is the one who labelled it his. Excuse too generic to hear.

Pick: candidate 3. Draft 1 below; will tighten for the light's own voice
and to make the eating visible (fork in the slice) within 160 chars.
"""

# Draft 2: draft 1 ran 166 chars. Tightened to fit, gave the light its own
# voice ("by my light") and made the eating visible ("fork in ... slice")
# while keeping the tidying/tidied echo that carries the final turn.
LINE = (
    "3 a.m. by my light, fork in Dad's last cake slice, iced name: "
    "'Just tidying the letters.' At breakfast you'll blame your brother — "
    "he tidied the D at midnight."
)


def main() -> None:
    print(LINE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass


if __name__ == "__main__":
    main()

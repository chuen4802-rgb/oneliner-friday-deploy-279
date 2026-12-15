"""One Line, Real Pain: Deploying on a Friday.

Candidate selection (humor first, originality second, then
recognisability and concision; scores out of 10 per axis):

 1. "Never deploy on a Friday." H2 O1 R10 C10 - the stock slogan
    itself; instant loss on originality.
 2. "I deployed on Friday and ruined my weekend." H3 O2 R9 C8 -
    true, flat, no turn and no specific scene.
 3. "Friday deploy: see you on the incident bridge." H5 O4 R8 C9 -
    recognisable, but the bridge-call ending is well worn.
 4. "Staging said ship it; production said see you at 3 a.m."
    H7 O6 R9 C9 - personification works, still a familiar frame.
 5. "I changed one button colour Friday; by Saturday checkout
    had chosen a colour too: error red." H7 O7 R8 C8 - visual,
    but the setup spends half the line on a button.
 6. "My Friday deploy took 90 seconds; the rollback took all
    weekend, largely because I was the rollback." H8 O8 R9 C8 -
    strong role reversal, slightly explained rather than shown.
 7. "I put my phone on Do Not Disturb after the Friday deploy;
    PagerDuty read it as a personal challenge." H8 O7 R9 C8 -
    brand-specific and funny; the dare joke is a known shape.
 8. "I deployed at 4:58 Friday to get ahead of Monday; Monday
    arrived at 2:13 a.m. Saturday through my pager." H8 O8 R9 C7 -
    good time twist, two clocks make it a touch busy.
 9. "Friday's canary deploy sang all evening; at 3:07 a.m. it
    became a smoke alarm that knew my number." H8 O9 R7 C8 -
    fresh image, but canary deploys narrow the audience.
10. "I shipped a harmless tooltip at 4:58 Friday; by Saturday
    support was using it to explain the outage." H7 O8 R8 C8 -
    dry and specific, the punch is more wry than funny.
11. "I cherry-picked a fix for Friday's deploy; by Saturday,
    production had picked me for the incident bridge." H7 O8 R7
    C8 - neat wordplay, cherry-pick is insider vocabulary.
12. "Friday's hotfix set off alarms all weekend; I spent
    Saturday as the fire extinguisher." H7 O7 R8 C8 - the
    hot/alarm/extinguisher chain is one metaphor too many.
13. "Tests green, dashboard green, deploy Friday at five; my
    face at 3 a.m. reflected in a red graph." H6 O8 R8 C7 -
    atmospheric, but the joke lands softly.
14. "I renamed a button Friday at five; by Saturday the button
    had renamed my weekend 'incident bridge'." H7 O8 R8 C8 -
    clean reversal, bridge ending again.
15. "Deployed a typo fix Friday; by 5:04 the only typo left
    was my weekend, now spelled 'on-call'." H8 O8 R9 C8 - close
    runner-up; 'spelled on-call' needs a half-beat to parse.
16. "I shipped a feature flag Friday at 4:58; turns out it was
    a red flag - it paged me twice before Saturday coffee."
    H9 O9 R10 C9 - WINNER. A real deploy mechanism (feature
    flag) flips into its idiom twin (red flag) in four words,
    the 4:58 timestamp is the exact moment every deployer
    recognises, and 'twice before Saturday coffee' gives a
    concrete, countable consequence instead of a generic ruined
    weekend. No slogan, no explanation, one breath.
"""

import os

# Final line: 110 characters, single line, no trailing newline on disk.
ENTRY = (
    "I shipped a feature flag Friday at 4:58; turns out it was a red flag"
    "—it paged me twice before Saturday coffee."
)


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.strip() == ENTRY and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()

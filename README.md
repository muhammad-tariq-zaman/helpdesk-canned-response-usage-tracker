# helpdesk-canned-response-usage-tracker

Track canned-response usage from a CSV: UNUSED, STALE after 90 days, or ACTIVE, most used first.

Sample input is included (sample-responses.csv).

## How to run

```sh
python3 main.py sample-responses.csv
```

## Example output

```
Canned response usage: 5 responses
CR-01 Password reset instructions: 42 uses, last used 2 days ago - ACTIVE
CR-04 Wi-Fi password help: 25 uses, last used 400 days ago - STALE
CR-02 VPN setup guide: 18 uses, last used 9 days ago - ACTIVE
CR-05 New starter welcome: 3 uses, last used 120 days ago - STALE
CR-03 Printer troubleshooting: 0 uses, never used - UNUSED
1 unused, 2 stale, 2 active.
```

Standard library only. Run the tests with `python3 -m unittest discover`.

# zero-decisions-b1873r

A make.fun entry for the meeting excuse bounty.

## Entry Line

```
Three hours, zero decisions, one action item — I took it: sleep.
```

## Usage

```bash
# Default output
python3 main.py
cat /output/entry.txt

# Custom output path
ENTRY_OUT=/tmp/my_entry.txt python3 main.py
cat /tmp/my_entry.txt
```

## Details

- Python 3 standard library only
- Writes exactly one line under 160 characters
- Honors `ENTRY_OUT` environment variable if set

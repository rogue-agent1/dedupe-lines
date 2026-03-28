# dedupe-lines
Remove duplicate lines from files or stdin. Supports case-insensitive, count, and in-place modes. Zero dependencies.
## Usage
```
python3 dedupe_lines.py file.txt
cat list.txt | python3 dedupe_lines.py -i -c
python3 dedupe_lines.py file.txt --inplace --no-blank
```

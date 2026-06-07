# Word Counter

A simple Python command-line program that counts the number of words in a text file.

## How it works
- The program reads the entire contents of the file you provide.
- It uses Python’s `split()` to break the text into words based on whitespace.
- The word count is the length of the resulting list.

## Requirements
- Python 3.x

## Usage
1. Open a terminal in the project folder: `Word Counter`
2. Run:

```bash
python src/main.py
```

3. Enter the filename when prompted (for example: `sample_file/sample.txt`).

## Example
```text
Enter file name : sample_file/sample.txt
The number of words in the file 'sample_file/sample.txt' is: 9
```

## Error handling
- If the file cannot be found, the program prints:
  - `Error: The file '<name>' was not found.`
- Any other exceptions are printed as:
  - `An error occurred: <message>`


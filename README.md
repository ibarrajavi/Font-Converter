# font-converter

A small CLI utility for converting font files. Currently only supports `.ttf` to `.woff2`.

## Dependencies

Install with:

```bash
pip install -r requirements.txt
```

## Usage

```bash
python converter.py myfont.ttf
```

The converted file is saved to the same directory as the input file.

## Notes

[Typer](https://typer.tiangolo.com/) is included to make it straightforward to add support for additional font formats as subcommands down the line.

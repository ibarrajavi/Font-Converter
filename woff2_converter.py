# Third-party imports
import typer
from fontTools.ttLib import TTFont

# Standard library
from pathlib import Path

# Initialize Typer
app = typer.Typer()

@app.command()
def woff2_converter(ttf: str) -> Path:
    """
    This function converts a font `.ttf` file to a `.woff2` file format

    Args:
        ttf - any valid ttf font file

    Returns:
        the converted woff2 font file
    """
    # Defining the font file path
    ttf_path = Path(ttf)

    # Verify that the font file actually exists
    if ttf_path.is_file():
        print("Found font file.")
        # If the path was found, save the parent directory
        ttf_dir = str(ttf_path.parent.resolve())
        # Strip the file extension to reuse later
        ttf_name = str(ttf_path.name).removesuffix(".ttf")
    else:
        raise FileNotFoundError("Font file not found. Aborting...")

    # Load the TrueType font
    font = TTFont(ttf_path)

    # Set the flavor to 'woff2'
    font.flavor = 'woff2'

    # Save the WOFF2 file to the parent directory
    woff2_path = Path(ttf_dir) / f"{ttf_name}.woff2"
    print("Converting to WOFF2...")
    font.save(woff2_path)

    # Verify that the WOFF2 file was saved
    if not woff2_path.is_file():
        raise RuntimeError("Conversion failed. Aborting...")

    print("File converted successfully!")
    return woff2_path

if __name__ == "__main__":
    app()
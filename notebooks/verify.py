"""Execute the analysis in a fresh kernel without modifying the source notebook."""
from pathlib import Path
import nbformat
from nbclient import NotebookClient

if __name__ == "__main__":
    path = Path(__file__).with_name("exploratory_analysis.ipynb")
    notebook = nbformat.read(path, as_version=4)
    NotebookClient(notebook, timeout=180, kernel_name="python3").execute(cwd=str(path.parents[1]))
    print(notebook.cells[-2].outputs[0].text)

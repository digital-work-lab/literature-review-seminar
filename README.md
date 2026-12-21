<p align="center">
    <img alt="Seminar Logo" src="https://raw.githubusercontent.com/fs-ise/literature-review-seminar/main/assets/images/lr-seminar.png" width="600px">
</p>

<div align="center">

[![Offered by: FS/ISE](https://img.shields.io/badge/Offered%20by-FS%2FISE-blue)](https://fs-ise.github.io/literature-review-seminar/)
[![DOI](https://zenodo.org/badge/741438884.svg)](https://doi.org/10.5281/zenodo.13893025)
[![Spelling Check](https://github.com/fs-ise/literature-review-seminar/actions/workflows/spelling.yml/badge.svg)](https://github.com/fs-ise/literature-review-seminar/actions/workflows/spelling.yml)
![Links Fix](https://github.com/fs-ise/literature-review-seminar/actions/workflows/links_fix.yml/badge.svg)
![Documentation Status](https://img.shields.io/github/actions/workflow/status/fs-ise/literature-review-seminar/pages.yml?label=documentation)
![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-green.svg)

</div>

# The Literature Review Seminar

Welcome! The Literature Review Seminar is organized by Prof. Dr. Gerit Wagner and FS ISE.
You can find more information on the following pages:

- [Project page](https://fs-ise.github.io/literature-review-seminar/)
- [Syllabus](https://fs-ise.github.io/literature-review-seminar/docs/syllabus.html)
- [Teaching notes](https://fs-ise.github.io/literature-review-seminar/docs/teaching_notes.html)

## Building the materials

The website and slides are built with [Quarto](https://quarto.org/).
Teaching evaluations (badges and charts) are maintained in `course.yml`.

```sh
pip install -r requirements.txt

# Preview the website and slides
quarto preview

# Render the website to _site/
make site

# Render the website and slide PDFs (requires Docker)
make all
```

Slides are in `slides/`, and pages and teaching notes are in `docs/`.

## Citation

Wagner, G. (2024). The Literature Review Seminar. Zenodo. https://doi.org/10.5281/zenodo.13893025

## License

The contents are licensed under the [CC-BY 4.0 License](https://creativecommons.org/licenses/by/4.0/).

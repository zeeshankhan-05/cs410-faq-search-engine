# Data source, attribution, and license

## Provenance

The collection contains 70 manually selected, shortened FAQ entries adapted from the Python Software Foundation's official documentation. The supplied prototype records its original source date as November 22, 2026. The completion review checked all 70 entries against the corresponding official FAQ sections on November 22, 2026.

- [General Python FAQ](https://docs.python.org/3/faq/general.html): 20 entries.
- [Library and Extension FAQ](https://docs.python.org/3/faq/library.html): 20 entries.
- [Programming FAQ](https://docs.python.org/3/faq/programming.html): 30 entries.
- [CPython FAQ source files](https://github.com/python/cpython/tree/main/Doc/faq): reStructuredText originals also consulted during review.
- [Python copyright](https://docs.python.org/3/copyright.html).
- [Python history and license](https://docs.python.org/3/license.html).

Each record contains its official section URL. Source pages are live documents and may change after this review; the bundled JSON is the fixed corpus for this experiment. No source page needs to be downloaded to run the project.

## Adaptation summary

Questions were selected from three FAQ pages and sometimes lightly simplified. Answers were condensed and paraphrased, with full examples, links, and caveats omitted. IDs and section fields were added for retrieval and evaluation. This is an adapted subset, not an official or complete FAQ release. It is not endorsed by the PSF.

In the completion review, all IDs and questions were retained, source links were made section-specific, and `library-037` was corrected to distinguish standard streams from ordinary files: closing a Python standard-stream object leaves its underlying C descriptor open. Ordinary files opened with `open` normally close both layers. No other answer text changed. The 20 benchmark queries and labels were preserved byte for byte.

Use the linked official answers for complete guidance. Short summaries can omit qualifications; the collection is for an information-retrieval course experiment.

## Notices and redistribution

Copyright (c) 2001 Python Software Foundation; All Rights Reserved.

The upstream copyright page also lists:

- Copyright © 2000 BeOpen.com. All rights reserved.
- Copyright © 1995–2000 Corporation for National Research Initiatives. All rights reserved.
- Copyright © 1991–1995 Stichting Mathematisch Centrum. All rights reserved.

Python software and documentation are licensed under the **Python Software Foundation License Version 2**. Examples, recipes, and code in the documentation are additionally available under the Zero-Clause BSD license; this additional code license does not replace the PSF terms for FAQ prose.

[PYTHON_LICENSE.txt](PYTHON_LICENSE.txt) retains the complete upstream CPython license text downloaded during review, including PSF v2, historical agreements, and the documentation-code license. PSF v2 requires retention of the license and copyright notice and a brief summary of modifications for distributed derivatives. This file supplies the adaptation summary. Keep both this file and `PYTHON_LICENSE.txt` with redistributed copies of the adapted collection.

The Python license applies to upstream/adapted material, not automatically to independently written application code. No new blanket code license is assigned by this completion pass. Public repository access permits grading and inspection; it does not erase upstream obligations.

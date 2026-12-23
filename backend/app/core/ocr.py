from functools import lru_cache
from typing import Any

# TODO: Remove this, don't want to store state in server
res: dict[str, Any] = {}


# TODO: Make properties configurable
@lru_cache(maxsize=1)
def get_ocr_engine() -> Any:
    """Load PaddleOCR on first use.

    Importing and constructing it takes up to a minute, so keep it out of
    application startup. This also lets the app be imported (tests, OpenAPI
    client generation) without PaddleOCR installed.
    """
    from paddleocr import PaddleOCR

    return PaddleOCR(
        use_doc_orientation_classify=False,
        use_doc_unwarping=False,
        use_textline_orientation=False,
    )

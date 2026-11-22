"""Allow ``python -m edgar_valuation``."""

import sys

from .cli import main

sys.exit(main())

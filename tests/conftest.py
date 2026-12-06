# Project Drishti Genomics. Copyright (c) 2026 Ashutosh Sinha <ajsinha@gmail.com>. All rights reserved. PROPRIETARY AND CONFIDENTIAL.
"""The framework console's fixtures and hooks (tools/fwconsole.py): the console and browser tests of tests/console and tests/framework use them."""
import fwconsole

if fwconsole.console_tests():
    fwconsole.export(globals())

# -*- coding: utf-8 -*-
"""Write the 40-question unit test (unit_test.py) into the pages of Lessons 01–17, which have no content file.
Data: unit_tests_L01_L17.py (TESTS = {lesson: (TEST_V, TEST_G)}).
Usage: python3 tools/lesson_builder/patch_test.py          # every lesson in TESTS
       python3 tools/lesson_builder/patch_test.py 3 14     # some lessons
L18+ get the same test from build_lesson.py (TEST_V, TEST_G in content_NN.py)."""
import glob, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import unit_test as UT
from unit_tests_L01_L17 import TESTS

REPO = os.path.dirname(os.path.dirname(HERE))
nums = [int(x) for x in sys.argv[1:]] or sorted(TESTS)
for n in nums:
    f = glob.glob(os.path.join(REPO, "lessons", f"Lesson{n:02d}_*.html"))[0]
    page = open(f, encoding="utf-8").read()
    tv, tg = TESTS[n]
    new = UT.replace_section(page, UT.section(n, tv, tg, page))
    if new != page:
        open(f, "w", encoding="utf-8").write(new)
    print(f"L{n:02d}", os.path.basename(f), "test 20 + 20", "updated" if new != page else "unchanged")

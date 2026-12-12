import os
import runpy
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent
FILES = [ROOT / "portfoliodjango/portfolio_project/settings.py", ROOT / "portfolio-modelo-django/DjangoProject/settings.py"]

class SettingsTests(unittest.TestCase):
    def test_missing_key_fails_closed(self):
        for path in FILES:
            with self.subTest(path=path), patch.dict(os.environ, {}, clear=True):
                with self.assertRaises(RuntimeError):
                    runpy.run_path(str(path))

    def test_production_defaults(self):
        for path in FILES:
            with self.subTest(path=path), patch.dict(os.environ, {'DJANGO_SECRET_KEY': 'test-only-key', 'DJANGO_ALLOWED_HOSTS': 'site.test, other.test'}, clear=True):
                s = runpy.run_path(str(path))
                self.assertFalse(s['DEBUG'])
                self.assertEqual(s['SECRET_KEY'], 'test-only-key')
                self.assertEqual(s['ALLOWED_HOSTS'], ['site.test','other.test'])

    def test_explicit_local_debug(self):
        for path in FILES:
            with self.subTest(path=path), patch.dict(os.environ, {'DJANGO_DEBUG':'1'}, clear=True):
                s = runpy.run_path(str(path))
                self.assertTrue(s['DEBUG'])
                self.assertTrue(s['SECRET_KEY'])
                self.assertIn('localhost', s['ALLOWED_HOSTS'])

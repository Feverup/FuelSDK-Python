import os
import unittest

import FuelSDK
import suds


class TestImport(unittest.TestCase):
    def test_import_fuelsdk(self):
        self.assertEqual(FuelSDK.__version__, '2.0.0')

    def test_suds_version(self):
        self.assertTrue(suds.__version__.startswith('1.'))

    def test_suds_patch_applied(self):
        from suds.mx import appender as suds_appender
        from FuelSDK.suds_patch import _PropertyAppender

        self.assertIs(suds_appender.PropertyAppender, _PropertyAppender)

    def test_compileall_objsamples(self):
        import compileall
        import pathlib

        root = pathlib.Path(__file__).resolve().parents[1]
        success = compileall.compile_dir(
            str(root / 'objsamples'),
            quiet=1,
        )
        self.assertTrue(success)


if __name__ == '__main__':
    unittest.main()

import os
import unittest

from FuelSDK import ET_Client


@unittest.skipUnless(
    os.environ.get('FUELSDK_LIVE_TESTS') == '1',
    'Set FUELSDK_LIVE_TESTS=1 and configure credentials to run live tests.',
)
class TestETClientLive(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.client = ET_Client(False, False)

    def test_auth_token_and_refresh_key_differ_after_forced_refresh(self):
        auth_token1 = self.client.authToken
        refresh_key1 = self.client.refreshKey

        self.client.refresh_token_with_oAuth2(True)

        self.assertNotEqual(auth_token1, self.client.authToken)
        self.assertNotEqual(refresh_key1, self.client.refreshKey)


if __name__ == '__main__':
    unittest.main()

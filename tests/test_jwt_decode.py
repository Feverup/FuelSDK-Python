import time
import unittest
from unittest.mock import patch

import jwt

from FuelSDK import ET_Client


class TestJwtDecode(unittest.TestCase):
    @patch.object(ET_Client, 'build_soap_client')
    def test_jwt_params_populate_auth_fields(self, mock_build_soap):
        secret = 'appsignature-secret-with-enough-bytes-for-hs256'
        expires_in = 3600
        token = jwt.encode(
            {
                'request': {
                    'user': {
                        'oauthToken': 'oauth-token',
                        'internalOauthToken': 'internal-token',
                        'expiresIn': expires_in,
                        'refreshToken': 'refresh-token',
                    }
                }
            },
            secret,
            algorithm='HS256',
        )

        client = ET_Client(
            False,
            False,
            {
                'clientid': 'client-id',
                'clientsecret': 'client-secret',
                'appsignature': secret,
                'jwt': token,
            },
        )

        self.assertEqual('oauth-token', client.authToken)
        self.assertEqual('internal-token', client.internalAuthToken)
        self.assertEqual('refresh-token', client.refreshKey)
        self.assertGreater(client.authTokenExpiration, time.time())
        mock_build_soap.assert_called_once()


if __name__ == '__main__':
    unittest.main()

import unittest

from FuelSDK import ET_Client


def make_client(**overrides):
    client = ET_Client.__new__(ET_Client)
    client.client_id = 'client-id'
    client.client_secret = 'client-secret'
    client.refreshKey = None
    client.account_id = None
    client.scope = None
    client.authorization_code = 'auth-code'
    client.redirect_URI = 'https://example.com/callback'
    client.application_type = 'server'
    for key, value in overrides.items():
        setattr(client, key, value)
    return client


class TestCreatePayload(unittest.TestCase):
    def test_public_app_payload(self):
        client = make_client(application_type='public')

        payload = client.create_payload()

        self.assertEqual(client.client_id, payload['client_id'])
        self.assertEqual(client.redirect_URI, payload['redirect_uri'])
        self.assertEqual(client.authorization_code, payload['code'])
        self.assertEqual('authorization_code', payload['grant_type'])
        self.assertNotIn('client_secret', payload)

    def test_web_app_payload(self):
        client = make_client(application_type='web')

        payload = client.create_payload()

        self.assertEqual('authorization_code', payload['grant_type'])
        self.assertEqual(client.client_id, payload['client_id'])
        self.assertEqual(client.client_secret, payload['client_secret'])
        self.assertEqual(client.redirect_URI, payload['redirect_uri'])
        self.assertEqual(client.authorization_code, payload['code'])

    def test_server_app_payload(self):
        client = make_client(application_type='server')

        payload = client.create_payload()

        self.assertEqual('client_credentials', payload['grant_type'])
        self.assertEqual(client.client_id, payload['client_id'])
        self.assertEqual(client.client_secret, payload['client_secret'])
        self.assertNotIn('code', payload)
        self.assertNotIn('redirect_uri', payload)

    def test_refresh_token_payload(self):
        client = make_client(refreshKey='refresh-key')

        payload = client.create_payload()

        self.assertEqual('refresh_token', payload['grant_type'])
        self.assertEqual('refresh-key', payload['refresh_token'])


if __name__ == '__main__':
    unittest.main()

import unittest
from unittest.mock import Mock

from FuelSDK.rest import ET_Constructor


class TestETConstructor(unittest.TestCase):
    def test_soap_success_response(self):
        response = (
            200,
            {
                'OverallStatus': 'OK',
                'Results': [{'ID': 1}],
                'RequestID': 'req-123',
            },
        )

        result = ET_Constructor(response, rest=False)

        self.assertTrue(result.status)
        self.assertEqual(200, result.code)
        self.assertEqual('OK', result.message)
        self.assertEqual('req-123', result.request_id)
        self.assertEqual([{'ID': 1}], result.results)

    def test_soap_more_data_available(self):
        response = (
            200,
            {
                'OverallStatus': 'MoreDataAvailable',
                'Results': [{'ID': 1}],
            },
        )

        result = ET_Constructor(response, rest=False)

        self.assertTrue(result.status)
        self.assertTrue(result.more_results)

    def test_rest_success_response(self):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = [{'id': 1}]

        result = ET_Constructor(mock_response, rest=True)

        self.assertTrue(result.status)
        self.assertEqual(200, result.code)
        self.assertEqual([{'id': 1}], result.results)


if __name__ == '__main__':
    unittest.main()

import runpy
import sys
from io import StringIO
from pathlib import Path
from unittest import TestCase
from unittest.mock import MagicMock, patch

ROOT = Path(__file__).resolve().parents[1]
SAMPLES_DIR = ROOT / 'objsamples'


class SampleResults:
    """Mock results object that supports list- and dict-style access used in samples."""

    def __getitem__(self, key):
        if isinstance(key, int):
            return {'NewID': 1, 'id': 1}
        if key == 'id':
            return 1
        if key == 'count':
            return 0
        if key == 'items':
            return []
        raise KeyError(key)

    def __contains__(self, key):
        return key in ('id', 'NewID', 'count', 'items')

    def __len__(self):
        return 1

    def __iter__(self):
        return iter([{'NewID': 1, 'id': 1}])


def make_response(message='OK', status=True, code=200, more_results=False):
    response = MagicMock()
    response.status = status
    response.code = code
    response.message = message
    response.results = SampleResults()
    response.more_results = more_results
    response.request_id = 'req-123'
    return response


class MockETClientModule:
    def __init__(self):
        self.stub = MagicMock()
        self.stub.AddSubscriberToList.return_value = make_response('AddSub OK')
        self.stub.CreateDataExtensions.return_value = make_response('Create DE OK')

    def ET_Client(self, *args, **kwargs):
        return self.stub

    def __getattr__(self, name):
        if name == 'ET_Client':
            return self.ET_Client
        if name.startswith('ET_'):
            return self._object_factory
        raise AttributeError(name)

    def _object_factory(self, *args, **kwargs):
        obj = MagicMock()
        response = make_response()
        obj.post.return_value = response
        obj.get.return_value = response
        obj.patch.return_value = response
        obj.delete.return_value = response
        obj.getMoreResults.return_value = make_response(more_results=False)
        obj.send.return_value = make_response('Send OK')
        return obj


def run_sample(sample_name):
    sample_path = SAMPLES_DIR / sample_name
    buffer = StringIO()
    old_stdout = sys.stdout
    old_path = sys.path[:]
    mock_module = MockETClientModule()

    try:
        sys.stdout = buffer
        sys.path.insert(0, str(ROOT))
        sys.modules['ET_Client'] = mock_module
        with patch('builtins.quit'):
            runpy.run_path(str(sample_path), run_name='__main__')
    finally:
        sys.stdout = old_stdout
        sys.path = old_path
        sys.modules.pop('ET_Client', None)

    return buffer.getvalue()


class TestObjSamplesMock(TestCase):
    def test_sample_list_prints_response_messages(self):
        output = run_sample('sample_list.py')

        self.assertIn('Message: OK', output)
        self.assertIn('Post Status: True', output)
        self.assertIn('Patch Status: True', output)
        self.assertIn('Delete Status: True', output)
        self.assertNotIn('Caught exception', output)

    def test_sample_profileattribute_prints_response_message(self):
        output = run_sample('sample_profileattribute.py')

        self.assertIn('Message: OK', output)
        self.assertNotIn('Caught exception', output)

    def test_sample_helper_add_subscriber_prints_response_messages(self):
        output = run_sample('sample_helper_AddSubscriberToList.py')

        self.assertIn('Message: OK', output)
        self.assertIn('AddSubResponse Status: True', output)
        self.assertNotIn('Caught exception', output)

    def test_all_samples_avoid_corrupted_response_references(self):
        for sample_path in sorted(SAMPLES_DIR.glob('sample_*.py')):
            with self.subTest(sample=sample_path.name):
                output = run_sample(sample_path.name)

                self.assertNotIn('Responsstr', output)
                self.assertNotIn("name 'e' is not defined", output)
                self.assertNotIn('getResponsstr', output)
                self.assertNotIn('postResponsstr', output)


if __name__ == '__main__':
    unittest.main()

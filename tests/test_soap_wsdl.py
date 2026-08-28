import os
import unittest
from unittest.mock import Mock

import suds.client
from suds.bindings import document as suds_document
from suds.mx.appender import Content
from suds.sax.element import Element
from suds.sudsobject import Property

from FuelSDK.suds_patch import _PropertyAppender, _bodycontent


class TestSoapPatches(unittest.TestCase):
    def test_property_appender_patch_is_active(self):
        from suds.mx import appender as suds_appender

        self.assertIs(suds_appender.PropertyAppender, _PropertyAppender)

    def test_document_bodycontent_patch_is_active(self):
        self.assertIs(suds_document.Document.bodycontent, _bodycontent)

    def test_property_appender_skips_none_values(self):
        mock_marshaller = Mock()
        mock_marshaller.node.return_value = Element('Child', ns=('ns0', 'http://example.com'))
        appender = _PropertyAppender(mock_marshaller)
        parent = Element('Parent', ns=('ns0', 'http://example.com'))
        prop = Property('Example')
        prop.set(None)

        appender.append(parent, Content(tag='Example', value=prop))

        self.assertEqual([], list(parent))
        mock_marshaller.node.assert_called_once()


class TestSoapWSDL(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        wsdl_path = os.path.abspath(
            os.path.join(
                os.path.dirname(__file__),
                '..',
                'FuelSDK',
                'ExactTargetWSDL.xml',
            )
        )
        cls.wsdl_url = 'file:///' + wsdl_path.replace('\\', '/')
        try:
            cls.client = suds.client.Client(
                cls.wsdl_url,
                faults=False,
                cachingpolicy=1,
            )
        except Exception as exc:
            cls.client = None
            cls.setup_error = exc

    def setUp(self):
        if self.client is None:
            self.skipTest(
                'Bundled WSDL requires network access to resolve imported XSD: '
                f'{self.setup_error}'
            )

    def test_factory_create_retrieve_request(self):
        retrieve_request = self.client.factory.create('RetrieveRequest')
        self.assertIsNotNone(retrieve_request)

    def test_factory_create_simple_filter_part(self):
        filter_part = self.client.factory.create('SimpleFilterPart')
        self.assertIsNotNone(filter_part)

    def test_factory_create_array_of_object_definition_request(self):
        describe_request = self.client.factory.create('ArrayOfObjectDefinitionRequest')
        self.assertIsNotNone(describe_request)


if __name__ == '__main__':
    unittest.main()

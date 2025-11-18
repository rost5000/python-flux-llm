import unittest

from flask import json

from llm_summarator.models.error import Error  # noqa: E501
from llm_summarator.models.summarization_request import SummarizationRequest  # noqa: E501
from llm_summarator.models.summarization_response import SummarizationResponse  # noqa: E501
from llm_summarator.test import BaseTestCase


class TestDefaultController(BaseTestCase):
    """DefaultController integration test stubs"""

    def test_summarize_text(self):
        """Test case for summarize_text

        Generate a summary from text
        """
        summarization_request = {"text":"The resort Southern Palms Beach Club & Resort is located only around 230 m from the nearest bars and restaurants. The nearest town is Bridgetown. In the vicinity of the hotel are a number of shopping facilities and a supermarket. For evening dancing you will find a nightclub in a distance of approx. 500 m. The following attractions can be reached from the hotel: Caribbean Wax Museum and Barbados Museum & historical Society. For mobility there is a taxi rank (around 10 m away). The airport (BGI) is approx. 10 km away. The hotel and airport are linked by a shuttle (for a fee)."}
        headers = { 
            'Accept': 'application/json',
            'Content-Type': 'application/json',
        }
        response = self.client.open(
            '/api/v1/summarize',
            method='POST',
            headers=headers,
            data=json.dumps(summarization_request),
            content_type='application/json')
        self.assert200(response,
                       'Response body is : ' + response.data.decode('utf-8'))


if __name__ == '__main__':
    unittest.main()

import connexion
from typing import Dict
from typing import Tuple
from typing import Union

from llm_summarator.domain import SummarizeRequest, SummarizeResponse
from llm_summarator.service import summarize_document

from llm_summarator.infrastructure.presentation.controller.model.error import Error  # noqa: E501
from llm_summarator.infrastructure.presentation.controller.model.summarization_request import SummarizationRequest  # noqa: E501
from llm_summarator.infrastructure.presentation.controller.model.summarization_response import SummarizationResponse  # noqa: E501
from llm_summarator import util


def summarize_text(body):  # noqa: E501
    """Generate a summary from text

    Accepts a JSON object with a text field and returns a summarized version of the text. # noqa: E501

    :param body: The text to be summarized.
    :type body: dict | bytes

    :rtype: Union[SummarizationResponse, Tuple[SummarizationResponse, int], Tuple[SummarizationResponse, int, Dict[str, str]]
    """
    # if connexion.request.is_json:is_json
    #     body = SummarizationRequest.from_dict(connexion.request.get_json())  # noqa: E501
    # response = summarize_document(body['text'])
    return SummarizationResponse(summary=summarize_document(body['text']))

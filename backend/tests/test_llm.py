"""Tests for LLM response parsing without making API requests."""

from types import SimpleNamespace
from unittest import IsolatedAsyncioTestCase
from unittest.mock import AsyncMock, patch

from pydantic import ValidationError

from backend.app.core.llm import llm_client
from backend.app.modules.assistant.schemas import ChatResponse


class LLMClientTests(IsolatedAsyncioTestCase):

    @staticmethod
    async def parse_content(content: str) -> ChatResponse:
        create = AsyncMock(
            return_value=SimpleNamespace(
                choices=[
                    SimpleNamespace(
                        message=SimpleNamespace(content=content),
                    )
                ]
            )
        )
        sdk_client = SimpleNamespace(
            chat=SimpleNamespace(
                completions=SimpleNamespace(create=create),
            )
        )
        with patch.object(llm_client, "_get_client", return_value=sdk_client):
            return await llm_client.complete_structured([], ChatResponse)

    async def test_parses_valid_json(self) -> None:
        response = await self.parse_content(
            '{"customer_reply":"Здравствуйте!","manager_hint":"Предложите O-complex Balance."}'
        )

        self.assertEqual(response.customer_reply, "Здравствуйте!")
        self.assertEqual(response.manager_hint, "Предложите O-complex Balance.")

    async def test_parses_plain_text_fields(self) -> None:
        response = await self.parse_content(
            "customer_reply: Здравствуйте!\nmanager_hint: Предложите O-complex Balance."
        )

        self.assertEqual(response.customer_reply, "Здравствуйте!")
        self.assertEqual(response.manager_hint, "Предложите O-complex Balance.")

    async def test_invalid_response_raises_original_validation_error(self) -> None:
        with self.assertRaises(ValidationError) as raised:
            await self.parse_content("Ответ без ожидаемых полей")

        self.assertEqual(raised.exception.errors()[0]["type"], "json_invalid")

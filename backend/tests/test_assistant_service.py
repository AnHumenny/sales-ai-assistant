from unittest import IsolatedAsyncioTestCase
from unittest.mock import AsyncMock, patch

from backend.app.modules.assistant.schemas import ChatResponse
from backend.app.modules.assistant.service import process_message


class AssistantServiceTests(IsolatedAsyncioTestCase):
    async def test_passes_message_and_knowledge_to_structured_llm(self) -> None:
        expected = ChatResponse(
            customer_reply="Hello, how can I help?",
            manager_hint="Ask what the customer needs next.",
        )

        with patch(
            "app.modules.assistant.service.llm_client.complete_structured",
            new_callable=AsyncMock,
            return_value=expected,
        ) as complete_structured:
            result = await process_message("Do you have this product?")

        self.assertEqual(result, expected)
        complete_structured.assert_awaited_once()
        llm_messages = complete_structured.await_args.args[0]
        user_context = llm_messages[1]["content"]
        self.assertIn("Do you have this product?", user_context)
        self.assertIn('Knowledge base (reference data):\n{}', user_context)
        self.assertIs(complete_structured.await_args.args[1], ChatResponse)

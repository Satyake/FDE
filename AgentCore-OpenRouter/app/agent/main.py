from langchain.agents import AgentState, create_agent
from langchain.tools import tool
from langgraph.checkpoint.memory import InMemorySaver
from bedrock_agentcore.runtime import BedrockAgentCoreApp
from bedrock_agentcore.identity.auth import requires_api_key
#from model.load import load_model
from langchain_openai import ChatOpenAI
import os
#from dotenv import load_dotenv
app = BedrockAgentCoreApp()

SYSTEM_PROMPT="You are a helpfull assistant, you will decide on the claim"

USER_PROMPT=""" CLM9001: a flight from chicago to boston was cancelled, and
the next flight left the following evening. The traveller asks for 1180$ for
the delay, with four receipts: a hotel flight of 520$, meals for 180$, a taxi for 240$,
the plan pays reasonable expenses after a delay of 12 hours or more up to 1500$"""

class Claim(AgentState, total=False):
    claim:str
    proposal:str
    note:str
    decision:str

#class Claim(TypedDict, total=False):
#    messages: Annotated[list[AnyMessage], add_messages]
#    claim: str
#    proposal: str
#    note: str
#    decision: str


@tool
def add_numbers(a: int, b: int) -> int:
    """Return the sum of two numbers"""
    return a + b

@requires_api_key(
    provider_name=os.environ["AGENTCORE_CREDENTIAL_OPENROUTER_NAME"]
)
async def get_api_key(*, api_key:str):
    return api_key


OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"
checkpointer = InMemorySaver()

#tools = [add_numbers]


@app.entrypoint
async def invoke(payload, context):
    prompt = payload.get("prompt") if isinstance(payload, dict) else None
    if not isinstance(prompt, str) or not prompt:
        yield {"error": "payload must be a JSON object with a non-empty string 'prompt'"}
        return
    openrouter_api_key = await get_api_key()

    luna = ChatOpenAI(model="openai/gpt-6-luna", base_url=OPENROUTER_BASE_URL,
                    api_key=openrouter_api_key)
    agent = create_agent(
    model=luna,
    system_prompt=SYSTEM_PROMPT,
    checkpointer=checkpointer,
    state_schema=Claim)



    session_id = context.session_id or "default-session"
    config = {"configurable": {"thread_id": session_id}}

    async with await agent.astream_events(
        {"messages": [{"role": "user", "content": prompt}]},
        config,
        version="v3",
    ) as stream:
        async for message in stream.messages:
            blocks = (await message.output).content_blocks
            if blocks:
                yield {"node": message.node, "content": blocks}


if __name__ == "__main__":
    app.run()

#call the runtime
#agentcore invoke --runtime agent --payload '{"prompt":"CLM9001: a flight from chicago to boston was cancelled, and the next flight left the following evening. The traveller asks for 1180$ for the delay, with four receipts: a hotel flight of 520$, meals for 180$, a taxi for 240$,the plan pays reasonable expenses after a delay of 12 hours or more up to 1500$"}'


from agents import Runner, set_tracing_disabled
import chainlit as cl
# from configuration.config import MODEL
from my_agents.simple_agent import agent

set_tracing_disabled(True)


@cl.on_chat_start
async def chat_start_msg():
    await cl.Message(content = "How can I Help you today").send()

# Handle incoming user messages
@cl.on_message
async def on_message(msg: cl.Message):
    try:
        result = await Runner.run(agent, input = msg.content)
        await cl.Message(content=result.final_output).send()

    except Exception as e:
        print("Error:", e)
        await cl.Message(content="Something went wrong.").send()


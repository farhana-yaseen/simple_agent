
from agents import Agent
from configuration.config import MODEL


agent = Agent(
    name = "FAQ Agent",
    instructions = """
    You are a helpful FAQ bot.  
    """,
    model = MODEL,
    
)
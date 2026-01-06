from livekit.agents import (
    Agent,
    RunContext,
    function_tool,
)
from .prompts import INSTRUCTIONS
from ..arduino import ArduinoController
import asyncio
import datetime
from typing import Any

class Assistant(Agent):
    def __init__(self) -> None:
        
        super().__init__(
            instructions=INSTRUCTIONS,
        )

    @function_tool()
    async def lookupWeather(
        self, 
        context: RunContext,
        location: str
    ) -> dict[str, Any]:
        """
        Lookup the weather for a given location.
        
        Args: 
            location (str): The location to lookup the weather for.
        
        Returns:
            dict[str, Any]: The weather for the given location.
        """
        return {
            'weather': 'sunny',
            'temperature': 22,
        }

    @function_tool()
    async def lookupTime(
        self,
        context: RunContext,
    ) -> dict[str, Any]:
        """
        Lookup the current time.
        
        Returns:
            dict[str, Any]: The current time.
        """
        return {
            "time": datetime.datetime.now().strftime("%I:%M %p")
        }